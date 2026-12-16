## Palestra · contatore delle sessioni (Jody, 28/11/2026; soglie 01/12/2026).
## Variabile autonoma: conta le sessioni davvero svolte da Sara e rappresenta il suo livello di
## allenamento, separata da Corruption e Interest Simon. Prima del 25 non esisteva: si ricostruisce
## dai fatti dei giorni 2 (sempre), 8 (facoltativa), 13 (facoltativa), 15, 17 (sempre), 20 (facoltativa), 23 (sempre).
## Progressi (complimenti di Simon) a 8 sessioni; primo allenamento in coppia a 8 sessioni e Interest Simon 25,
## con il montaggio una sola volta (simon_coppia_fatto).

default palestra_sessioni = 0
default palestra_ultimo_giorno = 0
default palestra_generici_svolti = 0
default simon_rifiuti_coppia = 0
default simon_allenamento_livello = 0

define PALESTRA_SOGLIA_PROGRESSI = 8
define PALESTRA_SOGLIA_COPPIA = 8
define SIMON_SOGLIA_COPPIA = 25

init python:
    def palestra_sessioni_passate():
        """Le sessioni fino al giorno 23, ricostruite dai flag (le sessioni obbligatorie sono 4)."""
        facoltative = ("ep1_palestra_da_sola", "ep1_d13_palestra", "ep2_d20_palestra")
        return 4 + sum(1 for f in facoltative if fatto(f))

    def palestra_allinea():
        """Porta il contatore almeno al valore ricostruito (una volta sola, prima della prima sessione contata)."""
        if store.palestra_ultimo_giorno == 0:
            store.palestra_sessioni = max(store.palestra_sessioni, palestra_sessioni_passate())

    def palestra_sessione():
        """Una sessione svolta oggi: +1, al massimo una volta al giorno."""
        palestra_allinea()
        if store.palestra_ultimo_giorno != store.giorno:
            store.palestra_ultimo_giorno = store.giorno
            store.palestra_sessioni += 1

    def palestra_progressi_pronti():
        return store.palestra_sessioni >= PALESTRA_SOGLIA_PROGRESSI and not fatto("simon_progressi_fatto")

    def palestra_coppia_pronta():
        return (store.palestra_sessioni >= PALESTRA_SOGLIA_COPPIA
                and valore_interest("simon") >= SIMON_SOGLIA_COPPIA
                and not percorso("simon").chiuso
                and store.simon_rifiuti_coppia < 3
                and not fatto("simon_coppia_fatto"))


    def simon_registra_primo_allenamento():
        segna("simon_coppia_fatto")
        store.simon_rifiuti_coppia = 0
        interest("simon", 2, "Sara trained with Simon as his partner.")
        nota_sara("simon", "I trained with him, not for him. We ended up on the mats laughing at the ceiling.")
        tappa("simon", 4)


label palestra_invito_coppia:
    si "I'm doing my own session now. Want to do it with me?"
    menu:
        "Train with him.":
            return True
        "Another time.":
            if simon_rifiuti_coppia == 2:
                n "If you turn Simon down again, training together will no longer be available for the rest of this playthrough."
                menu:
                    "Train with him.":
                        return True
                    "Confirm the refusal.":
                        pass
            $ simon_rifiuti_coppia += 1
            s "I'll do my own session today."
            return False


label palestra_lat_machine:
    $ cg("Evening at the gym. Medium two-shot in training clothes, Simon beside the lat pulldown pointing out the thigh pad while Sara sits at the machine", "images/cg/ep3/d29_g3_lat_regolazione.webp")
    si "Bring the pad down a notch. Sit steady and pull your elbows towards your sides. The bar comes down to your upper chest."
    n "On the first pull Sara leans back far enough to see the light directly above her."
    si "Stay there. Let your elbows do the moving."
    $ via_cg()
    $ cg("Side angle of the same lat pulldown: Sara draws the bar toward her upper chest, torso steady; Simon watches from one step away", "images/cg/ep3/d29_g4_lat_correzione.webp")
    n "She tries again. This time she feels it between her shoulder blades."
    si "That's it. Keep that one."
    $ simon_allenamento_livello = 1
    $ interest("simon", 1, "Sara trained with Simon on the lat pulldown.")
    $ via_cg()
    return


## Rotazione dei generici: tappetini, cavi, gambe (terza variante, Jody 09/12), cardio dal 36, braccia e spalle dal 38.
label palestra_allenamento_generico:
    ## Quarta variante dal 36 (Jody, 11/12): cardio e resistenza. La rotazione passa da 3 a 4.
    ## Quinta dal 38 (Jody, 16/12): braccia e spalle. Dal 38 la rotazione è di cinque.
    $ _generico = palestra_generici_svolti % 5 if giorno >= 38 else (3 if giorno >= 36 and palestra_generici_svolti % 4 == 3 else palestra_generici_svolti % 3)
    if _generico == 4:
        $ cg("Evening at the gym. Medium shot of Sara in training clothes facing the wall mirror, lifting a pair of dumbbells out to shoulder height, looking straight at her own reflection", "images/cg/ep3/d38_e4_spalle.webp")
        n "Arms and shoulders. She picks up the dumbbells she used to think were for other people. She does three sets in front of the mirror, facing it, and she only looks at the clock once."
        n "When she lifts her bag afterwards her arm shakes. She lets it. She's stopped minding that people can see it working."
    elif _generico == 3:
        $ cg("Evening at the gym. Medium side shot of Sara in training clothes on a rowing machine mid-stroke, flushed, a row of treadmills and cross-trainers behind her", "images/cg/ep3/d36_e5_vogatore.webp")
        n "Cardio today. Ten minutes on the treadmill, ten on the rowing machine, ten on the cross-trainer, which she has never once called by its real name."
        n "Then stretching, until her heartbeat stops being something she can hear."
    elif _generico == 2:
        $ cg("Evening at the gym. Medium shot of Sara in training clothes at the leg press, pushing the platform away with both feet, the stationary bikes and a leg curl machine behind her", "images/cg/ep3/d31_g3_sola_gambe.webp")
        n "Legs today. Ten minutes on the bike to warm up, then the leg press, then the leg curl, where she counts every repetition out loud under her breath."
        n "She finishes stretching on the mats with her forehead nearly on her knees. Tomorrow the stairs at home are going to have opinions."
    elif _generico == 0:
        $ cg("Wide view of the mats at the gym in the evening, Sara in training clothes taking a free spot at the end of the row after her warm-up", "images/cg/ep3/d29_g3_sola_tappetini.webp")
        n "Sara finishes warming up, then takes a free spot by the mats. By the time she's done, there's barely anyone left in that corner of the gym."
    else:
        $ cg("Medium profile of Sara in training clothes working through a set at the cable machine on her own, evening gym floor behind her", "images/cg/ep3/d29_g3_sola_cavi.webp")
        n "Sara works through her sets on the cable machine. On the way out she stops by the mats to stretch."
    $ palestra_generici_svolti += 1
    $ via_cg()
    return


## Livello 2 con Simon · goblet squat (Jody, 09/12/2026). Dopo la lat machine, alla prima visita utile.
## Simon +1; +2 se Sara gli chiede di contare le ripetizioni ad alta voce.
label palestra_goblet_squat:
    $ cg("Evening at the gym. Medium two-shot in training clothes: Simon holding a dumbbell upright against his chest to demonstrate, Sara facing him with her feet apart, copying his stance", "images/cg/ep3/d31_g4_goblet_mostra.webp")
    si "New one. Goblet squat. You hold it like a cup, against your chest. Elbows down."
    si "Then you sit back between your knees. Not over them. Between them."
    n "He shows her once, slowly. It looks easy. It is not easy."
    s "Between them. Right."
    $ via_cg()
    $ cg("Side angle: Sara low in a goblet squat with the dumbbell held against her chest, back straight; Simon crouched a step away, watching her knees", "images/cg/ep3/d31_g5_goblet_giu.webp")
    n "On the first one her heels lift. On the second they stay down, and she feels it everywhere at once."
    si "That's it. Chest up. You've got it."
    menu:
        sp "Twelve of these. I'm going to lose count by six."
        "«Count them for me. Out loud.»":
            s "Count them for me. Out loud. Otherwise I'll cheat."
            si "One. ...Two. Don't smile, you'll lose your back. Three."
            n "She smiles anyway. He counts all twelve, a little slower at the end, as if he were giving her extra time."
            $ interest("simon", 2, "Sara asked Simon to count her squats out loud.")
        "Count them herself.":
            n "She counts under her breath. Simon watches her knees and says nothing until the last one."
            si "Twelve. Clean. I'm writing that down."
            $ interest("simon", 1, "Sara trained with Simon on the goblet squat.")
    $ simon_allenamento_livello = 2
    $ via_cg()
    return


## Evento quotidiano · la nuova iscritta (Jody, 11/12/2026). Aiutarla Confidence +1.
label palestra_nuova_iscritta:
    $ cg("The gym in the evening: Nell, a nervous woman of about forty in a brand-new T-shirt, holding the handle of a cable machine; Sara in training clothes beside her showing the movement, Simon watching from a step away", "images/cg/ep3/d33_d1_nell.webp")
    si "Sara. Can I borrow you? It's her first time, and I think I'm making it worse."
    n "The woman beside him is about forty, in a T-shirt that still has the fold lines in it. She's holding the cable machine's handle as if it might be live."
    menu:
        sp "He's asking me. As if I were somebody who knows."
        "Show her.":
            $ segna("palestra_aiuta_nell")
            $ confidence(1, "Sara taught somebody at the gym.")
            s "I'm Sara. I was frightened of this one for a month."
            "Nell" "Nell. What does it do?"
            s "Nothing, unless you pull it. Pretend you're opening the curtains, and it's Sunday."
            n "Nell opens the curtains. The weights come up. She looks round to see who did it."
            si "Curtains. I've been saying «scapular retraction» for six years."
        "Leave it to him.":
            s "You'll be better at it than me."
            si "I really won't."
    $ via_cg()
    return


## Livello 3 con Simon · distensioni con manubri su panca piana (Jody, 11/12/2026; anticipato dal 36).
## Peso prudente Simon +1; serie più impegnativa con la sua assistenza Simon +2.
label palestra_panca:
    $ cg("The gym in the evening: Sara in training clothes lying on a flat bench with a light dumbbell in each hand, Simon standing beside the bench, two heavier dumbbells on the floor", "images/cg/ep3/d33_d2_panca.webp")
    si "On your back. Feet flat. These go up like you're pushing a door that opens into the sky."
    ## Solo se Sara ha spiegato le tende a Nell.
    if fatto("palestra_aiuta_nell"):
        s "You've been listening to me and Nell."
        si "I'm stealing it."
    n "He sets two pairs of dumbbells by the bench. One pair's hers. The other pair's an idea."
    menu:
        sp "I know which ones I'd have picked a month ago."
        "The ones you know.":
            n "Ten clean ones. On the last she isn't even shaking."
            si "That's yours now. Nobody can take that off you."
            $ interest("simon", 1, "Sara trained with Simon on the bench.")
        "The heavy ones. With him there.":
            $ via_cg()
            $ cg("Seen from above the flat bench: Sara on her back pushing two heavy dumbbells halfway up, Simon behind her head with his open hands under her wrists, not touching", "images/cg/ep3/d33_d3_assistenza.webp")
            n "He stands behind her head with his hands open under her wrists, not touching. On the seventh they stop halfway up."
            si "I'm here. I'm not helping. I'm just here."
            n "It goes up. Nobody's hands touched anything. She lies there looking at him upside down, and they both start laughing."
            $ interest("simon", 2, "Sara lifted the heavy ones with Simon there.")
    $ simon_allenamento_livello = 3
    $ via_cg()
    return


## Livello 4 con Simon · stacco rumeno coi manubri (Jody, 14/12/2026). Dopo la panca, alla prima visita utile.
## Correggersi allo specchio Simon +1; farsi sistemare i fianchi da lui Simon +2.
label palestra_stacco:
    $ cg("The gym in the evening: Sara in training clothes in front of the wall mirror holding two dumbbells, bending forward from the hips with her back rounded; Simon a step to the side, arms folded, amused", "images/cg/ep3/d36_e3_stacco_specchio.webp")
    si "Level four. Romanian deadlift. Legs nearly straight, and you fold. Like you're shutting a car door with your bum."
    s "That's the least professional thing you've ever said."
    si "Nell got it first time."
    n "She tries it in the mirror. Her back curls up like a question mark."
    menu:
        sp "It's the hips. I can see it's the hips. I just can't feel where they're meant to go."
        "Fix it in the mirror.":
            n "She watches herself and goes again, and again, until the question mark straightens into something like an answer."
            si "That one. Do ten of that one."
            $ interest("simon", 1, "Sara worked out the deadlift in the mirror.")
        "«Show me. Put them where they go.»":
            $ via_cg()
            $ cg("Close side view in front of the gym mirror: Sara bent forward from the hips with two dumbbells, back flat; Simon beside her with one hand flat on the small of her back and the other on the front of her hip, guiding her hips back", "images/cg/ep3/d36_e4_stacco_mani.webp")
            n "He stands beside her and puts one hand flat on the small of her back and the other on the front of her hip, the way he'd do it for anybody. Then he moves her hips back an inch."
            n "Everything lines up. She feels it all down the backs of her legs, like a string being tuned."
            si "That. Remember that."
            s "I'll remember that."
            n "He takes his hands away a second after he needs to. Maybe she imagined the second."
            $ interest("simon", 2, "Sara let Simon put her hips where they go.")
    $ simon_allenamento_livello = 4
    $ via_cg()
    return


## Livello 5 con Simon · trazioni alla sbarra (Jody, 16/12/2026; scheda del giorno 38). Dopo lo stacco, alla prima visita utile.
## Con l'elastico Simon +1; farsi sostenere per i fianchi Simon +2. Richiama la lat machine del primo livello.
label palestra_trazioni:
    $ cg("The gym in the evening: Simon standing beside a tall pull-up bar with a thick green resistance band over his shoulder and no weights in his hands; Sara in training clothes looking up at the bar with suspicion", "images/cg/ep3/d38_e1_sbarra.webp")
    si "Level five."
    n "He's standing under the bar. He isn't holding any weights. That's what worries her."
    s "No."
    si "You haven't heard what it is."
    s "It's {i}that{/i}. It's the one in films."
    si "First night, I sat you at the lat machine and you pulled the bar down to you. Remember? This is the same one. The bar's just stopped being polite."
    n "She jumps, and gets hold of it, and hangs there. It turns out she weighs exactly as much as she weighs."
    $ via_cg()
    menu:
        sp "The bar isn't coming down. It's going to have to be me."
        "«Give me the elastic.»":
            $ interest("simon", 1, "Sara did her first pull-ups with the elastic.")
            $ cg("Sara in training clothes at the top of a pull-up, chin over the bar, one foot in a stretched green resistance band, laughing in surprise at something on top of the lockers; Simon below looking up", "images/cg/ep3/d38_e2_elastico.webp")
            n "He loops the green band over the bar and under her foot. It pushes, like somebody giving her a leg-up over a wall."
            n "Her elbows bend. The ceiling comes a bit nearer. Then her chin's over the bar, and she can see the top of the lockers. There's a lost trainer up there."
            s "There's a {i}shoe{/i} up here!"
            si "That's been there since March. You're the first person who's seen it."
        "«You. Hold me up.»":
            $ interest("simon", 2, "Sara let Simon hold her up.")
            n "He stands behind her and puts his hands on her hips. They go most of the way round."
            si "I'm not going to lift you. I'm going to take off what you don't need. Ready? Pull."
            n "She pulls. Everything in her back wakes up at once. About halfway she feels his hands get lighter, and lighter, and she keeps going up."
            $ cg("Sara seen from behind in training clothes, halfway up a pull-up bar, back muscles working, smiling; Simon beside her and a little behind, looking up at her, one open hand hovering an inch below her hips and the other raised at her side, not touching", "images/cg/ep3/d38_e3_sostegno.webp")
            n "Her chin's over the bar. She looks down. He's holding his hands an inch away from her, open, to show her."
            s "When did you let go?"
            si "Ages ago."
            sp "I did that. The last bit. That was only me."
    $ simon_allenamento_livello = 5
    $ via_cg()
    return


## Evento quotidiano · la nuova bilancia (Jody, 11/12 e 14/12). Nessun effetto, nessun numero del peso.
default palestra_bilancia_volte = 0

label palestra_bilancia:
    if palestra_bilancia_volte == 0:
        $ cg("The gym by the changing rooms: a big new white smart scale with a screen, a handwritten note stuck to it; Sara in training clothes looking at it with suspicion", "images/cg/ep3/d36_e1_bilancia.webp")
        n "There's a new scale by the changing rooms. It's white and enormous and it has a screen, and somebody has stuck a note on it in Simon's handwriting: {i}Be nice to it. It cost more than me.{/i}"
        $ _bilancia_domanda = "It wants my shoes off and all my secrets."
    else:
        $ _bilancia_domanda = "The scale. It's watching me again."
    menu:
        sp "[_bilancia_domanda]"
        "Weigh yourself.":
            if palestra_bilancia_volte == 0:
                $ via_cg()
                $ cg("Close-up of Sara's hand holding a small printed ticket from the gym scale, the bottom line reading «Metabolic age: 24»", "images/cg/ep3/d36_e2_scontrino.webp")
                n "It thinks for a long time. Then it prints a ticket, like a bus."
                n "Sara doesn't read the weight. She reads the bottom line, where it says {i}Metabolic age: 24{/i}."
                sp "Twenty-four. I'll take that. I'll take that and run."
            elif palestra_bilancia_volte % 2:
                n "The scale prints its ticket. Sara folds it in half without reading it. It's become a sort of ritual."
            else:
                n "{i}Metabolic age: 24{/i}, again. It's the most consistent man in her life."
        "Walk past it.":
            if palestra_bilancia_volte == 0:
                n "Sara walks past. It lights up as she goes by anyway, hopefully, like a dog."
            else:
                n "The scale lights up as she goes past. She doesn't look. It doesn't hold it against her."
    $ palestra_bilancia_volte += 1
    $ via_cg()
    return
