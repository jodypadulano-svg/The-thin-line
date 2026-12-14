import ast
import unittest
from check import ROOT, count_line, facts, affected, hardcoded_partner, chat_outside_sessions, wrong_weekday, source

class ContinuityTests(unittest.TestCase):
    def test_exact_line(self):
        self.assertEqual(count_line("  old\nnew\nolder\n", "old"), 1)
    def test_flags(self):
        self.assertEqual(facts("segna('a')\nfatto('b')"), ({"a"}, {"b"}))
    def test_transitive(self):
        scenes = [{"id":"a","files":["a"]},{"id":"b","files":["b"],"depends_on":["a"]},{"id":"c","files":["c"],"depends_on":["b"]}]
        self.assertEqual(affected({"a"},scenes), {"a","b","c"})
    def test_unrelated(self):
        self.assertEqual(affected({"z"}, []), set())
    def test_flags_ignore_comments_and_dynamic(self):
        self.assertEqual(facts("## fatto('x')\nfatto('bacio_')\nfatto('chat_a')"), (set(), set()))
    def test_hardcoded_partner(self):
        self.assertEqual(len(hardcoded_partner("f", 'c "Hi Josh."\nc "Hi [nome_compagno]."')), 1)
    def test_chat_outside_sessions(self):
        line = 'discorso("x", "k", 1, orario=(17 * 60, 20 * 60))'
        self.assertEqual(len(chat_outside_sessions("f", line, [(22 * 60, 23 * 60)])), 1)
        self.assertEqual(chat_outside_sessions("f", line, [(18 * 60, 19 * 60)]), [])
    def test_wrong_weekday(self):
        text = 'call nuovo_giorno(15, "X")\n$ vai("casa", "Home — Monday evening")\n$ vai("casa", "Home — Tuesday")'
        self.assertEqual(len(wrong_weekday("f", text)), 1)


class DayOneContinuityTests(unittest.TestCase):
    def setUp(self):
        self.scene = source("game/episodio1/ep1_giorno01.rpy")

    def test_newsroom_times(self):
        # N-112 e N-114: mezz'ora fino al cappuccino e orologio della CG E1.
        times = [line.strip() for line in self.scene.splitlines() if 'vai("redazione",' in line]
        self.assertEqual(times[:2], [
            '$ vai("redazione", "The newsroom — 9:05 a.m.")',
            '$ vai("redazione", "The newsroom — 9:35 a.m.")',
        ])
        self.assertEqual(times[-1], '$ vai("redazione", "The newsroom — 5:00 p.m.")')

    def test_joanie_advice_after_both_answers(self):
        # N-113: la battuta e il pensiero vanno allo stesso livello del menu.
        after_choice = self.scene.split('"Say yes, with a sigh.":', 1)[1]
        self.assertIn('\n    ch "Wear something cute."\n    sp "Something cute. For the gym."', after_choice)


class DayThreeContinuityTests(unittest.TestCase):
    def setUp(self):
        self.scene = source("game/episodio1/ep1_giorno03.rpy")

    def test_novel_replies(self):
        # N-117 e N-121: il ricordo del lunedì è condizionale.
        hobby, story = self.scene.split('"Tell him about it, with passion.":')
        self.assertIn("You can't leave all the publicity to him.", hobby)
        self.assertRegex(story, r'if fatto\("ep1_prologo_scrive"\):\s+s "I spent an hour on Monday[^"]*"\s+else:\s+s "I don.t know yet\.')

    def test_wine_order(self):
        # N-119 e N-122: il calice è già in scena e anche Sara beve rosso.
        before, after = self.scene.split("Two more bottles of this for the table.")
        self.assertIn("glass of red he was drinking when they arrived", before)
        self.assertIn("The red sounds good. I'd like the risotto", after)

    def test_home_after_drive(self):
        # N-120: la scena e l'ambiente devono cambiare prima del pensiero finale.
        home = self.scene.split('without the radio."')[1].split('sp "A spreadsheet.')[0]
        self.assertIn("$ ambiente(None)", home)
        self.assertIn('$ vai("casa", "Home — night")', home)
        self.assertIn("images/cg/ep1/d4_soggiorno_sera.webp", home)


class DayFourContinuityTests(unittest.TestCase):
    def setUp(self):
        self.scene = source("game/episodio1/ep1_giorno04.rpy")
        self.bar = self.scene.split("label ep1_d4_aperitivo:")[1].split("label ep1_d4_rifiuta_giro:")[0]

    def test_article_known_to_barbara(self):
        # N-123 e N-124: il cinema resta privato nel ramo del parcheggio.
        self.assertRegex(self.bar, r'if fatto\("ep1_d3_proposta_cinema"\):\s+ba "And you\. The girl with the cinema\."\s+else:\s+ba "And you\. The girl with the car park\.')
        self.assertLess(self.scene.index("desk at nine sharp"), self.scene.index("read your cinema piece just after nine"))

    def test_lunch_clock_is_local(self):
        # T-042: la chat di trama si apre alle 13 senza avviare una sessione libera.
        self.assertIn("call chat_josh_d4", self.scene)
        chat = self.scene.split("label chat_josh_d4:")[1].split("    return")[0]
        self.assertIn("renpy.dynamic(telefono_minuti_ora=giorno * 1440 + 13 * 60)", chat.split("show screen telefono_chat")[0])
        self.assertNotIn("telefono_minuti_fine", chat)

    def test_bar_framing_and_water(self):
        # N-125 e N-126: niente vino prima della scelta né tramonto al saluto.
        arrival, later = self.bar.split('sp "Take the drink?"')
        self.assertIn('d4_06_bar_colleghe.webp", crop=(0.0, 0.06, 0.75, 0.75)', arrival)
        self.assertNotIn("d4_06_bar_colleghe", later)
        farewell = later.split("call fine_retroscena")[1]
        self.assertIn('d4_11_barbara_sguardo.webp", crop=(0.42, 0.01, 0.57, 0.57)', farewell)
        self.assertRegex(farewell, r'elif fatto\("ep1_d4_drink_barbara"\) or fatto\("ep1_d4_lasciarsi_andare"\):\s+sp "Delicious\? The drink\? Me\?"')

    def test_bar_times_and_taxi(self):
        # N-127 e N-129: ogni orario precede l'azione corrispondente.
        cues = ["7:00 p.m.", "d4_06_", "7:30 p.m.", "d4_07_", "9:00 p.m.", "d4_10_",
                "10:00 p.m.", "pays for everyone", "Delicious, by the way.", "disappears into a taxi"]
        positions = [self.bar.index(cue) for cue in cues]
        self.assertEqual(positions, sorted(positions))

    def test_night_clothes(self):
        # N-128: il gesto è comune, la camicetta solo dopo l'aperitivo.
        night = self.scene.split("label ep1_d4_notte:")[1]
        out, home = night.split('\n    else:\n')
        self.assertIn('if fatto("ep1_aperitivo_accettato"):', out)
        self.assertIn("d4_notte_gesto_gola", out)
        self.assertNotIn("d4_notte_gesto_gola", home)
        self.assertIn("d4_03_jessica_vestito", home)
        self.assertIn('\n    n "Before she switches off the light, she touches her own throat.', home)


class DayFiveContinuityTests(unittest.TestCase):
    def setUp(self):
        self.scene = source("game/episodio1/ep1_giorno05.rpy")

    def test_coffee_and_lunch(self):
        # N-130, N-134: il guasto segue la promessa, il pranzo precede il retroscena.
        cues = ["I'll buy you the bad coffee", "The machine broke at ten", "walks away down the corridor",
                "They share his salad", "call inizio_retroscena"]
        positions = [self.scene.index(cue) for cue in cues]
        self.assertEqual(positions, sorted(positions))

    def test_home_and_film(self):
        # N-131, N-132: il ringraziamento dipende dalla risposta in ufficio.
        evening, film = self.scene.split("label ep1_d5_film:")
        self.assertIn('vai("casa", "Home — 7:15 p.m.")', evening)
        self.assertIn("comes home at a quarter past seven", evening)
        self.assertRegex(film, r'if fatto\("ep1_d5_risposta_daniel"\):\s+c "[^"]*sticking up for me[^"]*"\s+else:\s+c "[^"]*letting it go')

    def test_joanie_branch(self):
        # N-133, N-135: il commento iniziale e il rientro seguono il ramo effettivo.
        header, scene = self.scene.split("label ep1_d5:")
        self.assertNotIn("no new choices or scores", header)
        self.assertIn("ep1_d5_daniel_bello", header)
        self.assertIn('segna("ep1_d5_daniel_bello")', scene)
        self.assertIn("his head on a cushion", scene.split("d5_josh_aspetta_divano.webp")[1])


class DaySixContinuityTests(unittest.TestCase):
    def setUp(self):
        self.scene = source("game/episodio1/ep1_giorno06.rpy")

    def test_grateful_on_both_paths(self):
        shopping = self.scene.split("label ep1_d6_spesa:")[1].split("call inizio_retroscena")[0]
        self.assertRegex(shopping, r'if fatto\("ep1_d5_howard_minuto"\):\s+sp "[^"]*back of his')
        thanks, coffee = shopping.split('"Insist on making him a coffee.":')
        self.assertIn('s "Thank you, Howard.', thanks)
        self.assertIn('s "Thank you, Howard.', coffee)

    def test_simon_at_the_lantern(self):
        bar = self.scene.split("label ep1_d6_locale:")[1]
        self.assertRegex(bar, r"calls Joanie's name from the bar\.\x22\s+si \x22Joanie!")
        self.assertNotIn("tracksuit", bar)
        self.assertIn("Where's the grey T-shirt?", bar)
        self.assertIn('sp "He was paying attention.', bar.split("Minute twelve.")[1])
        prompt = source("docs/prompt-immagini/inquadrature-giorno-06.md").split("**C3**")[1].split("**C4**")[0]
        self.assertIn("30-year-old man, 184 cm tall", prompt)

    def test_landing_light(self):
        night = self.scene.split("The landing — 1:40 a.m.")[1]
        cues = ["d6_pianerottolo_notte", "opens the door with his keys", "d6_soglia_spenta",
                "with Dissolve(0.15)", "goes out as they pass", "Poor man, he can't sleep."]
        positions = [night.index(cue) for cue in cues]
        self.assertEqual(positions, sorted(positions))


class DaySevenContinuityTests(unittest.TestCase):
    def setUp(self):
        self.scene = source("game/episodio1/ep1_giorno07.rpy")
        self.afternoon, self.night = self.scene.split("label ep1_d7_sera:")

    def test_sunday_exception_and_darius(self):
        self.assertIn("After last night at the Lantern, he slept until eleven.", self.scene)
        self.assertIn("since they were sixteen", self.scene)
        canon = source("docs/vademecum-regole-fondamentali.md")
        for name in ("Josh Barnett", "Darius Zedman"):
            self.assertIn(f"**{name}**, ha **27 anni**", canon)
        self.assertIn("27 anni", source("docs/personaggi/darius.md"))
        prompt = source("docs/prompt-immagini/inquadrature-giorno-07.md")
        self.assertIn("Darius from the reference image, a 27-year-old", prompt)

    def test_simon_callback(self):
        flag = 'if fatto("ep1_d6_ride_simon"):'
        breakfast = self.afternoon.split(flag)[1].split("    elif")[0]
        bedtime = self.night.split(flag)[1].split("    menu:")[0]
        self.assertIn("Very funny, apparently.", breakfast)
        self.assertIn("He made a joke of it at breakfast.", bedtime)

    def test_afternoon_clocks(self):
        writing, walk = self.afternoon.split('"A walk by the river with [nome_compagno].":')
        cues = ["2:30 p.m.", "4:15 p.m.", "heroine finally opens the door", "5:30 p.m."]
        positions = [writing.index(cue) for cue in cues]
        self.assertEqual(positions, sorted(positions))
        self.assertIn('\n            $ luogo_corrente = "Home — 5:30 p.m."\n            n "Sara stretches.', writing)
        self.assertLess(walk.index("3:30 p.m."), walk.index("The river — sunset"))
        self.assertLess(walk.index("The river — sunset"), walk.index("d7_07_panchina"))

    def test_bedroom_and_landing(self):
        initiative, end = self.night.split('"She\'s tired: sleep.":')
        cues = ["for the switch", "d7_09_iniziativa", "The lamp clicks off", "Oh. Hello.",
                "d7_11_maglietta", "his cheek warm against her chest", "slips it back on",
                "d7_notte_sara_sveglia"]
        positions = [initiative.index(cue) for cue in cues]
        self.assertEqual(positions, sorted(positions))
        self.assertIn('\n    $ luogo_corrente = "The landing — later that night"', end)
        self.assertIn("d6_pianerottolo_notte, crop=(335, 185, 400, 225)", end)


class DayEightContinuityTests(unittest.TestCase):
    def setUp(self):
        scene = source("game/episodio1/ep1_giorno08.rpy")
        self.before, rest = scene.split("label ep1_d8_simon:")
        self.gym, self.home = rest.split("label ep1_d8_casa:")

    def test_simon_diary(self):
        state = source("game/core/stato.rpy")
        stages = ast.literal_eval(state.split("TAPPE = ", 1)[1].split("\n    }", 1)[0] + "\n}")
        self.assertIn('$ tappa("simon", 3)', self.gym)
        self.assertTrue(stages["simon"][3].strip())

    def test_coat_before_both_outfits_and_extra_time(self):
        for locker in ("d8_03b_spogliatoio_top", "d8_spogliatoio"):
            cues = ["6:00 p.m.", "d8_04_simon_saluta", "half an hour", locker,
                    "6:05 p.m.", "05_manubrio", "6:50 p.m.", "fifteen minutes over"]
            positions = [self.gym.index(cue) for cue in cues]
            self.assertEqual(positions, sorted(positions))

    def test_shoulder_choices(self):
        accepted, verbal = self.gym.split("I'll do it myself, thanks.")
        self.assertIn("He's got such steady hands.", accepted)
        self.assertNotIn("Joanie's right", accepted)
        self.assertNotIn("ep1_d8_solo_voce", accepted)
        self.assertIn('segna("ep1_d8_solo_voce")', verbal)
        voice, other = self.home.split('if fatto("ep1_d8_solo_voce"):')[1].split('elif fatto("ep1_d8_seconda_spalla"):')
        self.assertIn("talked me through it", voice)
        self.assertIn("my other shoulder", other.split("else:")[0])
        self.assertNotIn("forty-five minutes fixing my shoulders", self.home)

    def test_number_only_saved_by_choice(self):
        save, decline = self.gym.split('"Save it.":')[1].split('"«Thanks. I\'ll ask Joanie.»":')
        for cue in ('segna("simon_numero")', 'da_numero("simon")', 'under «Simon», just in case she loses the sheet'):
            self.assertIn(cue, save)
            self.assertNotIn(cue, decline)

    def test_newsroom_and_home_clocks(self):
        focus, chat = self.before.split('"Chat with Joanie under the desk.":')
        self.assertLess(focus.index("12:30 p.m."), focus.index("By half past twelve"))
        self.assertLess(chat.index("3:55 p.m."), chat.index("finished at five to four"))
        self.assertIn('"Home — 7:40 p.m." if fatto("ep1_palestra_da_sola") else "Home — 6:50 p.m."', self.home)

    def test_glance_and_doorbell(self):
        glance = self.home.split('if fatto("ep1_d6_ride_simon"):')[1].split('No joke hiding')[0]
        dinner, sofa = glance.split('if fatto("ep1_d7_josh_precoce"):')[1].split("else:", 1)
        self.assertIn("his plate", dinner)
        self.assertIn("his laptop", sofa)
        self.assertNotIn("his plate", sofa)
        self.assertIn('suono("citofono_sara")', self.home)
        self.assertIn('suono("citofono")', source("game/episodio1/ep1_giorno07.rpy"))
        self.assertTrue((ROOT / "game/audio/suoni/citofono_sara.ogg").is_file())


class DayNineContinuityTests(unittest.TestCase):
    def setUp(self):
        scene = source("game/episodio1/ep1_giorno09.rpy")
        self.work, rest = scene.split("label ep1_d9_chiusa_fuori:")
        self.landing, self.visit = rest.split("label ep1_d9_da_howard:")

    def test_howard_diary_and_age(self):
        state = source("game/core/stato.rpy")
        stages = ast.literal_eval(state.split("TAPPE = ", 1)[1].split("\n    }", 1)[0] + "\n}")
        self.assertIn('tappa("howard", 3)', self.visit)
        self.assertIn("locked out", stages["howard"][3])
        self.assertIn("you're sixty-four", self.visit)
        self.assertIn("Howard White ha **64 anni**", source("docs/personaggi/howard.md"))

    def test_call_then_text_before_evening(self):
        self.assertNotIn('suono("telefono_vibra")', self.landing)
        self.assertLess(self.landing.index('suono("chiamata_uscita")'), self.landing.index("fifth ring"))
        self.assertTrue((ROOT / "game/audio/suoni/chiamata_uscita.ogg").is_file())
        self.assertLess(self.visit.index("[D9_MESSAGGIO_HOWARD]"), self.visit.index("The mess."))
        self.assertIn("I'm next door at Howard's.", source("game/core/telefono_casa.rpy"))

    def test_chat_clock(self):
        cues = ['"irritata"', "3:40 p.m.", "twenty minutes to arrive",
                "renpy.dynamic(telefono_minuti_ora=giorno * 1440 + d9_ora_joanie())",
                "telefono_minuti_ora % 60", 'show screen telefono_chat("amica")']
        positions = [self.work.index(cue) for cue in cues]
        self.assertEqual(positions, sorted(positions))
        self.assertNotIn("telefono_minuti_fine", self.work)
        self.assertIn("renpy.has_image(immagine, exact=True)", source("game/core/telefono.rpy"))

    def test_sitting_room_before_and_after_comfort(self):
        room = "images/cg/ep1/d9_soggiorno_howard.webp"
        self.assertTrue((ROOT / "game" / room).is_file())
        before, after = self.visit.split("label ep1_d9_abbraccio_finito:")
        self.assertLess(before.index("d9_06_caffe"), before.index(room))
        self.assertLess(before.index(room), before.index("slips off her coat"))
        self.assertLess(before.index("slips off her coat"), before.index("d9_07_pianto"))
        self.assertLess(after.index(room), after.index("photos of his mother"))


class DayTenContinuityTests(unittest.TestCase):
    def setUp(self):
        scene = source("game/episodio1/ep1_giorno10.rpy")
        self.flow, rest = scene.split("label ep1_d10_barbara:")
        self.morning, rest = rest.split("label ep1_d10_jessica:")
        self.lunch, rest = rest.split("label ep1_d10_oroscopi:")
        self.afternoon, self.home = rest.split("label ep1_d10_sera:")

    def test_wednesday_and_horoscopes(self):
        calls = ["call ep1_d10_" + name for name in ("barbara", "jessica", "oroscopi", "sera")]
        self.assertEqual([line.strip() for line in self.flow.splitlines() if "call ep1_d10_" in line], calls)
        meeting, desk = self.morning.split("9:50 a.m.")
        self.assertIn("9:30 a.m.", meeting)
        self.assertIn('if not fatto("ep1_d3_proposta_cinema"):', meeting.split("Riverside cinema")[0])
        self.assertIn("on my desk by four", desk)
        self.assertIn("1:10 p.m.", self.lunch)
        self.assertLess(self.afternoon.index("2:05 p.m."), self.afternoon.index("Scorpio, her own sign"))
        self.assertLess(self.afternoon.index("3:56 p.m."), self.afternoon.index("all twelve horoscopes on Barbara's desk"))
        self.assertIn("**Scorpione**", source("docs/personaggi/sara.md"))

    def test_shoulder_and_silent_acceptance(self):
        memory, choices = self.morning.split('"Accept without a word.":')
        bar, office = memory.split('if fatto("ep1_aperitivo_accettato"):')[1].split("else:")
        self.assertIn("Her hand on my shoulder", bar)
        self.assertIn("neckline", office)
        quiet, objection = choices.split('"Point out it isn\'t her job.":')
        self.assertIn("Sara nods", quiet)
        self.assertNotRegex(quiet, r'(?m)^\s*s "')
        self.assertIn('segna("ep1_d10_non_mio_compito")', objection)

    def test_collar_and_doorbell(self):
        closeup, replies = self.morning.split("Horoscopes need air.")
        self.assertLess(closeup.index("d10_01b_bottone"), closeup.index("Barbara has drawn her hand away"))
        self.assertEqual(replies.split('sp "The button."')[0].count("Sara's face as Barbara walks away"), 2)
        for scene, image in ((self.lunch, "d10_03_jessica_libri"), (self.afternoon, "d10_02_oroscopi")):
            opened, closed = scene.split('if fatto("ep1_d10_bottone_aperto"):')[1].split("else:", 1)
            self.assertIn(image + "_aperto.webp", opened)
            self.assertIn(image + ".webp", closed)
        landing = self.home.split("d10_05_cena")[0]
        self.assertIn('suono("citofono_sara")', landing)
        self.assertRegex(landing, r'if not fatto\("ep1_d10_bottone_aperto"\):\s+n "Inside, Sara .*undoes the top button')

    def test_howard_visit_and_shared_wall(self):
        dinner, night = self.home.split("The bedroom — 11:50 p.m.")
        full, brief = dinner.split('"Play it down.":')
        cues = ['if fatto("ep1_d9_aiuto_pulire"):', "I offered to go round", "He made coffee",
                "And then he cried", 'if fatto("ep1_d9_abbraccio"):', "So I hugged him",
                "he could knock on our door", "photos of his mum", 'if fatto("ep1_howard_caffe")']
        positions = [full.index(cue) for cue in cues]
        self.assertEqual(positions, sorted(positions))
        for reply in ("si", "forse", "no"):
            self.assertIn(f'fatto("ep1_howard_caffe") == "{reply}"', full)
        self.assertNotIn("ep1_howard_caffe", brief)
        for branch in (full, brief):
            self.assertRegex(branch, r'if complesso_crocerossina:\s+sp "And .*hand')
        self.assertIn('if not fatto("ep1_d9_abbraccio"):', night)
        self.assertLess(night.index("a bedspring creaks"), night.index("his bed was so close to ours"))


class DayElevenContinuityTests(unittest.TestCase):
    def setUp(self):
        scene = source("game/episodio1/ep1_giorno11.rpy")
        self.lunch, rest = scene.split("label ep1_d11_chiavi:")
        self.keys, rest = rest.split("label ep1_d11_visita:")
        self.visit, rest = rest.split("label ep1_d11_secondo_bottone:")
        self.button, self.secret = rest.split("label ep1_d11_retroscena:")

    def test_lunch_and_reading(self):
        together, alone = self.lunch.split('"Eat alone, and write.":')
        self.assertIn("I saw her look.", together)
        self.assertLess(alone.index("ambiente(None)"), alone.index("The square — 1:00 p.m."))
        sunday, today = alone.split('if fatto("ep1_d7_scrive"):')[1].split('else:', 1)
        self.assertIn("wrote on Sunday", sunday)
        self.assertLess(today.index('fatto("ep1_d4_capitolo_tre")'), today.index("She opened it."))
        self.assertLess(today.index("She opened it."), today.index("a drawer"))
        self.assertIn("The square — 2:00 p.m.", today)
        drawer, door = self.visit.split('if fatto("ep1_d11_pranzo_sola"):')[1].split("else:", 1)
        self.assertIn("opening a drawer", drawer)
        self.assertRegex(door, r'if fatto\("ep1_d7_scena_audace"\):\s+n ".*She stops there\.')

    def test_keys_and_messages(self):
        self.assertLess(self.keys.index("little pen hitting the bowl"), self.keys.index("got the days mixed up"))
        self.assertEqual(self.keys.count("Howard smiling in the doorway"), 2)
        self.assertLess(self.keys.index('segna("ep1_d11_numero_howard")'), self.keys.index('da_numero("howard")'))
        self.assertIn("[D11_RITARDO_JOSH]", self.keys)
        self.assertIn("Howard found them behind the post boxes!", self.keys)
        self.assertLess(self.visit.index('segna("ep1_d11_uscita_anticipata")'), self.visit.index("[D11_RIENTRO_SARA]"))
        for name in ("D11_CAFFE_SARA", "D11_CAFFE_HOWARD"):
            self.assertIn("[" + name + "]", self.visit)
            self.assertRegex(source("game/core/telefono_casa.rpy"), name + r' = ".*[Bb]ehind the post boxes')

    def test_second_look(self):
        self.assertEqual(self.visit.count("call ep1_d11_secondo_bottone"), 2)
        self.assertNotIn("jump ep1_d11_", self.visit)
        self.assertIn("This time she pretends", self.visit)
        self.assertIn("Once again she pretends", self.visit)
        two, one = self.button.split("else:")
        for branch, count, image in ((one, 1, "d11_09a"), (two, 2, "d11_09b")):
            self.assertIn(f'segna("ep1_d11_bottoni", {count})', branch)
            self.assertIn(image, branch)
            for effect in ('corruption(1,', 'interest("josh", -1,', 'interest("howard", 1,'):
                self.assertEqual(branch.count(effect), 1)
        self.assertNotIn("another button", one)

    def test_homecoming(self):
        landing, home = self.keys.split("Home — 7:40 p.m.")
        self.assertEqual(landing.count('suono("bussare")'), 2)
        self.assertLess(landing.rindex('suono("bussare")'), landing.index("d11_06_josh_howard"))
        self.assertTrue((ROOT / "game/audio/suoni/bussare.ogg").is_file())
        self.assertIn("pick up her boots", landing)
        self.assertRegex(home, r'(?m)^    if fatto\("ep1_d11_bottoni"\):\s+\$ cg\(.*d11_camicetta_specchio')
        self.assertIn("d11_sara_pantofole_rosa", home)
        self.assertEqual(home.count("Strange evening."), 1)
        self.assertNotIn("Howard washes one cup", self.visit)
        self.assertLess(self.secret.index('if fatto("ep1_d11_visita"):'), self.secret.index("Howard washes one cup"))
        self.assertLess(self.secret.index("Howard washes one cup"), self.secret.index("d11_07_copia"))


class DayTwelveContinuityTests(unittest.TestCase):
    def setUp(self):
        scene = source("game/episodio1/ep1_giorno12.rpy")
        self.flow, rest = scene.split("label ep1_d12_articolo:")
        self.morning, rest = rest.split("label ep1_d12_tazze:")
        self.cups, rest = rest.split("label ep1_d12_scaletta:")
        self.ladder, rest = rest.split("label ep1_d12_bonus_pov:")
        self.drawer, rest = rest.split("label ep1_d12_ritorno:")
        self.home, rest = rest.split("label ep1_d12_telefonata:")
        self.call, rest = rest.split("label ep1_d12_parla_simon:")
        self.simon, self.daniel = rest.split("label ep1_d12_parla_daniel:")

    def test_article_messages(self):
        first, second = self.morning.split('"Send it to Joanie first.":')
        self.assertIn('segna("ep1_d12_primo_josh")', first)
        self.assertIn("[D12_JOSH_PRIMO[2]]", first)
        self.assertIn('segna("ep1_d12_prima_joanie")', second)
        self.assertIn("[D12_VOCALE_JOANIE[0]]", second)
        self.assertIn("[D12_JOSH_SECONDO]", second)
        self.assertIn('\n    $ d12_archivia_joanie()', second)
        self.assertIn("[D12_RITARDO_JOSH]", second)

    def test_return_and_calendar(self):
        calls = ["call ep1_d12_" + name for name in ("ritorno", "ritaglio", "josh", "calendario", "telefonata")]
        positions = [self.flow.index(call) for call in calls]
        self.assertEqual(positions, sorted(positions))
        self.assertIn('if fatto("ep1_d11_rifiuta_invito") and fatto("ep1_d12_rifiuta_invito"):', self.flow)
        self.assertIn('segna("ep1_d12_secondo_sherry")', self.cups)
        self.assertIn("hands clasped under his chin", self.cups)
        self.assertIn('if fatto("ep1_d12_scaletta") or fatto("ep1_d12_secondo_sherry"):', self.home)
        self.assertIn("Home — 7:15 p.m.", self.home)
        self.assertIn("Home — 7:45 p.m.", self.home)
        for time in ("21:10", "19:30", "20:10"):
            self.assertIn("«J " + time + "»", self.home)
        for branch in (self.ladder, self.drawer):
            self.assertIn("third copy", branch)

    def test_ladder_and_collar(self):
        before, after = self.ladder.split("Light floods the corridor")
        self.assertNotIn("call ep1_d12_bonus_pov", before)
        self.assertIn('if valore_interest("howard") >= 15:', after)
        bonus, joke = after.split("call ep1_d12_bonus_pov")
        for image in ("d12_04_scaletta.webp", "d12_04b_scaletta_scalza.webp"):
            self.assertIn(image + '", crop=', before)
            self.assertLess(joke.index(image), joke.index("Sara looks down"))
        self.assertIn("He stares too.", joke)
        self.assertLess(self.call.index("ep1_d11_bottoni"), self.call.index("ep1_d10_bottone_aperto"))
        self.assertRegex(self.call, r'else:\s+sp "A whole life of buttoning')

    def test_joanie_knowledge(self):
        known, new = self.daniel.split('if fatto("ep1_d5_joanie"):')[1].split("else:", 1)
        self.assertIn("First you answer him back", known)
        self.assertIn("I answered Daniel back", new)
        self.assertIn('elif fatto("ep1_d8_solo_voce"):', self.simon)
        self.assertIn('elif fatto("ep1_d6_parla_simon"):', self.simon)
        self.assertIn("first evening at the gym", self.simon)
        self.assertLess(self.simon.index("Put his number at the bottom"), self.simon.index("Please tell me you saved it"))
        self.assertIn('if fatto("simon_numero"):', self.simon)


class DayThirteenContinuityTests(unittest.TestCase):
    def setUp(self):
        scene = source("game/episodio1/ep1_giorno13.rpy")
        self.day, rest = scene.split("label ep1_d13_festa:")
        self.party, rest = rest.split("label ep1_d13_terrazza:")
        self.terrace, rest = rest.split("label ep1_d13_chiude_sara:")
        self.refusal, rest = rest.split("label ep1_d13_cerniera:")
        self.zip, rest = rest.split("label ep1_d13_ritorno:")
        self.home, rest = rest.split("label ep1_d13_notte:")
        self.night = rest.split("label ep1_teaser:")[0]
        self.video = rest.split("label ep1_d13_videoclip:")[1]

    def test_saturday_memories(self):
        self.assertIn('if fatto("ep1_d3_sobrio") and fatto("ep1_d5_joanie"):', self.day)
        hands = self.day.split('segna("ep1_d13_mani_simon")')[1]
        self.assertLess(hands.index('if fatto("ep1_d8_solo_voce")'), hands.index('s "Show me. Hands on.'))
        self.assertLess(hands.index('s "Show me. Hands on.'), hands.index("d13_04_mani_simon"))
        self.assertIn("He was telling me what he does.", self.party)
        self.assertIn("At dinner you said he never talks about me.", self.party)
        door, coffee = self.party.split('if fatto("ep1_d3_romanzo_daniel"):')[1].split("else:", 1)
        self.assertIn("door that wasn't there before", door)
        self.assertIn("Three chapters and a lot of coffee", coffee)
        self.assertIn("One outgoing call", self.party)
        self.assertIn("light of the bedside lamp", self.home)
        self.assertIn("reaches out from under the covers", self.home)

    def test_terrace_paths(self):
        for version in (self.terrace, self.video):
            self.assertIn("And you smiled. Did you see the way he looked at you?", version)
            before, after = version.split('"Let him do it.":')
            self.assertNotIn("d13_11_cerniera", before)
            self.assertIn("VC_PP_DANIEL", before)
            self.assertIn('segna("ep1_d13_cerniera")', after)
            self.assertIn("call ep1_d13_chiude_sara", after)
        self.assertIn('segna("ep1_d13_cerniera_da_sola")', self.refusal)
        self.assertNotIn("d13_11_cerniera", self.refusal)
        self.assertNotIn("musica(None", self.terrace)
        self.assertIn('filmato("images/video/ep1/d13_11_cerniera.webm", stop_music=False)', self.zip)

    def test_phone_events(self):
        self.assertIn('d13_archivia("amica", D13_MANI, 20 * 60 + 15)', self.party)
        self.assertIn('d13_archivia("amica", D13_ROSSETTO, 23 * 60 + 20)', self.terrace)
        self.assertLess(self.night.index("renpy.dynamic(telefono_minuti_ora="), self.night.index("REPORT. NOW."))
        self.assertLess(self.night.index("hide screen telefono_chat"), self.night.index("d13_testo_daniel()"))
        self.assertIn('d13_archivia("daniel", _d13_sms_daniel, D13_ORA_NOTTE)', self.night)
        self.assertIn("«[_d13_sms_daniel]»", self.night)


class DayFourteenContinuityTests(unittest.TestCase):
    def setUp(self):
        self.scene = source("game/episodio2/ep2_giorno14.rpy")
        self.morning, rest = self.scene.split("label ep2_d14_pranzo:")
        self.lunch, rest = rest.split("label ep2_d14_cucina:")
        self.afternoon, rest = rest.split("label ep2_d14_manoscritto:")
        self.writing = rest.split("label ep2_d14_sera:")[0]

    def test_sunday_message(self):
        both = 'if fatto("ep1_d13_cerniera") and fatto("ep1_d13_pranzo_forse"):'
        first, rest = self.morning.split(both)[1].split('elif fatto("ep1_d13_cerniera"):')
        self.assertIn("Both of those were yes, Sara.", first)
        self.assertIn('elif fatto("ep1_d13_pranzo_forse"):', rest)
        self.assertIn("Brave girl.", rest)

    def test_hugo_recalls_saturday(self):
        memory, choices = self.lunch.split("menu:", 1)
        for flag in ("difende_josh", "sorride", "tace"):
            self.assertIn(f'fatto("ep1_d13_{flag}")', memory)
        smile = choices.split('"Smile at Hugo\'s joke.":')[1].split('sally "')[0]
        self.assertIn('if fatto("ep1_d13_sorride"):', smile)
        self.assertIn("Twice.", smile)

    def test_manuscript_before_milk(self):
        self.assertLess(self.afternoon.index("call ep2_d14_manoscritto"), self.afternoon.index("d14_08a_latte_finito"))
        monday = source("game/episodio2/ep2_giorno15.rpy")
        ending = "His palm was warm. It was the one thing all evening she hadn't had to think about."
        self.assertIn(ending, self.writing)
        self.assertIn(ending, monday)
        self.assertIn("aloud three times", self.writing)
        promise, rest = self.writing.split('if fatto("ep1_d13_magnus_pagine"):')[1].split("else:", 1)
        self.assertIn("He can have the pages on Monday", promise)
        self.assertIn("leaving the laptop open", rest)
        for flag in ("ep2_pagine_magnus", "ep2_d15_josh_letto_di_nascosto"):
            self.assertNotIn(f'segna("{flag}")', self.scene)
            self.assertIn(f'segna("{flag}")', monday)

    def test_room_and_chat(self):
        guard = 'if fatto("ep1_d7_scrive") or fatto("ep1_d11_pranzo_sola"):'
        _, cafe, walk = self.afternoon.split(guard)
        self.assertIn('if fatto("ep1_d11_pranzo_sola"):', cafe)
        self.assertIn("Open a drawer.", cafe)
        self.assertIn("I haven't got her to turn the handle yet.", cafe)
        written, unwritten = walk.split("else:", 1)
        self.assertIn("first line of that minute alone", written)
        self.assertIn("first line of the room", unwritten)
        for path in ("tools/telefono/amico.txt", "game/percorsi/argomenti_amico.rpy"):
            chat = source(path)
            self.assertEqual(chat.count("I found the first line for that minute alone"), 2)
            self.assertIn("Been thinking about that room. Any luck since coffee?", chat)
            self.assertIn("giorno in (14, 15)", chat)
            self.assertIn("giorno > 15", chat)


class DayFifteenContinuityTests(unittest.TestCase):
    def setUp(self):
        self.scene = source("game/episodio2/ep2_giorno15.rpy")

    def test_follow_up_only_when_pitched(self):
        listen, pitch = self.scene.split('"Pitch a follow-up.":')
        self.assertNotIn('segna("ep2_d15_proposta_barbara")', listen)
        self.assertIn('segna("ep2_d15_proposta_barbara")', pitch)
        tuesday = source("game/episodio2/ep2_giorno16.rpy")
        delivery = tuesday.split('if fatto("ep2_d15_proposta_barbara"):')[1].split('je "Have you got a minute?"')[0]
        self.assertIn("sent Barbara the paragraph", delivery)
        for day in (pitch, delivery):
            self.assertIn('if fatto("ep1_d3_proposta_cinema"):', day)

    def test_gym_memories_and_reps(self):
        simon = source("game/percorsi/chat_simon.rpy").split("label chat_simon_intro_2:")[0]
        self.assertEqual(simon.count('if fatto("ep1_palestra_da_sola"):'), 2)
        self.assertIn("I got your number from Gym squad", simon)
        self.assertIn("We slowed it down to three counts", simon)
        self.assertIn("show Sara how to do that on the cables", self.scene)
        for path in ("tools/telefono/simon.txt", "game/percorsi/argomenti_simon.rpy"):
            self.assertIn("I was supposed to be watching your elbows.", source(path))

    def test_mug_and_promise(self):
        self.assertLess(self.scene.index("a mug of tea waiting"), self.scene.index("call telefono_minuti_sessione"))
        self.assertIn("wraps her hand round the mug", self.scene)
        letter = self.scene.split('if fatto("ep1_d13_magnus_pagine"):')[1]
        overdue, other = letter.split('elif fatto("magnus_promessa_pagine"):')
        promised, requested = other.split("else:", 1)
        self.assertIn("a day later than promised", overdue)
        self.assertIn("as promised", promised)
        self.assertIn("as requested", requested)
        magnus = source("game/percorsi/chat_editore.rpy")
        self.assertLess(magnus.index('segna("magnus_promessa_pagine")'), magnus.index("label tel_chat_editore_intro_attesa_1_6:"))

    def test_daniel_resume_and_joanie_expiry(self):
        daniel = source("game/percorsi/chat_daniel.rpy")
        queued = daniel.split("label tel_chat_daniel_intro_2_5:")[1].split("label tel_chat_daniel_intro_2_6:")[0]
        self.assertIn('if fatto("ep2_d15_josh_letto_di_nascosto"):', queued)
        self.assertLess(queued.index("jump tel_chat_daniel_intro_2_2"), queued.index('msg("sara"'))
        self.assertIn("He read part of an earlier draft.", daniel)
        self.assertIn("$ daniel_tace = False", self.scene.split("label ep2_d15_daniel:")[1])
        for path in ("tools/telefono/amica.txt", "game/percorsi/argomenti_amica.rpy"):
            line = next(row for row in source(path).splitlines() if "amica_t1" in row)
            self.assertIn("and not fatto('ep2_d18_pranzo_daniel_confermato')", line)
            self.assertIn("giorno >= 18 or fatto('ep2_d18_pranzo_daniel_confermato')", line)


class DaySixteenContinuityTests(unittest.TestCase):
    def setUp(self):
        scene = source("game/episodio2/ep2_giorno16.rpy")
        self.office, rest = scene.split("label ep2_d16_hugo:")
        self.hugo, rest = rest.split("label ep2_d16_cena:")
        self.dinner, self.after = rest.split("label ep2_d16_retroscena:")

    def test_jessica_and_headline(self):
        self.assertIn("Has Barbara sent you", self.office)
        self.assertIn('if fatto("ep1_d10_jessica_chiesto"):', self.office)
        self.assertIn("you said I'd feel it too", self.office)
        self.assertIn("She chooses.", self.office)
        self.assertIn('\n    s "Eleven thirty. And I still need a headline."', self.office)
        self.assertLess(self.office.index("Eleven thirty."), self.office.index("tries the headline"))

    def test_visitors(self):
        self.assertIn("Home — Tuesday, 5:45 p.m.", self.hugo)
        self.assertIn("barely got in from work", self.hugo)
        self.assertIn('s "Yes, Hugo."', self.hugo)
        self.assertLess(self.dinner.index('suono("citofono")'), self.dinner.index("d16_04_tavolata"))
        self.assertIn("Two short buzzes and a long one.", self.dinner)
        self.assertIn("packet of biscuits under each arm", self.dinner)
        self.assertIn("And now you have to wait to hear back.", self.dinner)
        self.assertIn("I'll tell him before I go to lunch.", self.dinner)

    def test_darius_phone(self):
        chat = source("game/percorsi/chat_amico.rpy")
        self.assertIn('store.chat_log.get("amico", [])', chat)
        self.assertIn('if fatto("ep1_d13_biglietto_segreto"):', chat)
        coat = "She does. She sits on the bed and doesn't take her coat off."
        self.assertIn(coat, chat)
        for path in ("tools/telefono/amico.txt", "game/percorsi/argomenti_amico.rpy"):
            text = source(path)
            self.assertIn(coat, text)
            self.assertIn("[d16_darius_ricordo()]", text)
            self.assertIn("[d16_darius_pagine()]", text)
            self.assertNotIn("I opened the sent copy just to look at my name.", text)

    def test_private_diary(self):
        note = 'retroscena("amico", D16_CONFIDENZA_JACOB)'
        self.assertLess(self.after.index("It stays here."), self.after.index(note))
        self.assertLess(self.after.index(note), self.after.index("call fine_retroscena"))
        diary = source("game/core/diario.rpy")
        self.assertIn("D16_CONFIDENZA_JACOB not in darius.sai_tu", diary)
        self.assertNotIn("sa_sara.append(D16_CONFIDENZA_JACOB)", diary)
