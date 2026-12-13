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
