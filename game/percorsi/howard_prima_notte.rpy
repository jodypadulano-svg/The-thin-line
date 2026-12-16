## Howard · la serata «Twenty Steps» e la prima notte. Scheda approvata da Jody il 16/12/2026:
## docs/narrative/giorno38-howard-prima-notte-2026-12-16.md. La fissa il pianerottolo del giorno (o l'invito di Sara).
## Scala incompleta: il prossimo gradino, scene già scritte. Scala completa: cena, poi la camera col pigiama accettato
## (o rifiutato, con Interest Howard e Corruption sopra 50); altrimenti serata tranquilla.
## Howard non tocca Sara. Josh sa della cena: niente Corruption per l'uscita, nessun segreto, Suspicion +0.

default howard_rifiuti_camera = 0     ## No consecutivi al pigiama, solo in camera; un sì lo azzera.

init python:
    def howard_camera_possibile():
        return (store.howard_pigiama == "howard"
                or (store.howard_pigiama == "rifiutato" and valore_interest("howard") > 50 and store.sara_corruption > 50))


label howard_serata:
    $ vai("casa_howard", "Howard's kitchen — 7:30 p.m.")
    $ ambiente(None)
    $ musica("howard")
    $ cg("Howard's small kitchen in the evening: two plates on a plain table, no candles, an enormous lasagna in an old dish between them; Howard in his cardigan cutting a corner for Sara, still wearing one oven glove", "images/cg/ep3/d38_h2_lasagna.webp")
    if howard_visite <= 7:
        call howard_serata_gradino
        return
    n "No candles this time. No tie. Two plates on the kitchen table, two forks, and the radio talking to itself on the shelf."
    if fatto("howard_appuntamento_2"):
        sp "Last time he laid the table as if I might mark it. Tonight he's just put my plate where I sit."
        sp "I've got a place where I sit."
    if fatto("ep3_d37_tre_faccende"):
        ho "You'll be sore. After yesterday. I shouldn't have asked you for the third one."
        s "I didn't mind the third one."
        ho "No. I noticed that."
    n "The lasagna is the size of a suitcase. It's also, annoyingly, the best thing she's eaten all week."
    ho "She used to say you can tell if a person's happy by the corners. Happy people fight over the corners."
    n "He has cut her a corner. He's cut himself a piece from the middle."
    s "Where's yours?"
    ho "I've got mine."
    n "She yawns in the middle of the word «delicious» and has to say it again."
    ho "When did you last have an early night?"
    s "I don't know. March?"
    if fatto("ep3_d38_palestra"):
        sp "Work, then the gym, then this. My legs have already gone home."
    else:
        sp "I've been tired since Sunday. I've just been too busy to notice."
    if not howard_camera_possibile():
        n "They wash up. He tells her about the foreman."
        if howard_pigiama == "sara":
            ho "Those pyjamas. If you're not wearing them, you could always bring them here. Silk likes company."
            s "Goodnight, Howard."
        if howard_pigiama == "rifiutato":
            ho "Mind the step. All twenty of them."
        n "She's home by half past nine with a square of lasagna in foil for [nome_compagno]."
        $ segna("ep3_d38_howard_serata", "tranquilla")
        $ interest("howard", 1, "Sara had dinner at Howard's.")
        $ via_cg()
        return
    $ _howard_resta = False
    n "At nine the voice on the shelf changes. Howard puts down the tea towel as if somebody had come in."
    ho "That's the Wednesday play. I never miss the Wednesday play."
    s "On the radio? I didn't know they still did them."
    ho "Mother and I used to listen in her room. The good set's in there. This one's only for the weather."
    if fatto("howard_2_camera"):
        ho "You know the way. The lamp's better in there too."
    else:
        ho "It's only down the hall. There's nowhere to sit but the bed, I'm afraid. I never had anybody to buy a second chair for."
    menu:
        sp "It's a radio play. It's an old man and a radio play."
        "«Just the first act.»":
            $ _howard_resta = True
            $ interest("howard", 2, "Sara stayed for the Wednesday play.")
            $ corruption(1, "Sara went and sat in Howard's bedroom.")
            s "Just the first act."
            ho "The first act's the best one."
        "«I should get home, Howard.»" (rifiuto_howard=True):
            $ segna("ep3_d38_howard_serata", "tranquilla")
            $ interest("howard", 1, "Sara had dinner at Howard's.")
            ho "Then I'll tell you how it ends. I'm good at endings."
    $ via_cg()
    if _howard_resta:
        call howard_serata_camera
    return


## Il gradino mancante della scala, come il 32, il 34 e il 37 (Howard +2 per la visita).
label howard_serata_gradino:
    n "The lasagna is the size of a suitcase. It's also, annoyingly, the best thing she's eaten all week."
    ho "She used to say you can tell if a person's happy by the corners. Happy people fight over the corners."
    n "He has cut her a corner. He's cut himself a piece from the middle."
    s "Where's yours?"
    ho "I've got mine."
    $ _passo = howard_visite
    ## Il vestito Sara può ancora rifiutarlo: punti ed esito li dà howard_serata_abito.
    if _passo <= 6:
        $ segna("ep3_d38_howard_serata", "gradino")
        $ interest("howard", 2, "Sara came round for dinner.")
    if _passo <= 1:
        ho "The cups. The new ones. Nobody's had coffee out of them yet."
    elif _passo == 2:
        ho "The bulb in my bathroom. I stood on the edge of the bath and my knees told me not to be stupid."
    elif _passo == 3:
        ho "My mother's ragù. Half an hour, I'll show you the secret. You can take a jar to your [nome_compagno]."
    elif _passo == 4:
        ho "The curtains. You've got taste. I haven't. Never have."
    elif _passo == 5:
        ho "I found the old album. I'd rather not look at it by myself."
    elif _passo == 6:
        ho "Sara. Something's come in the post, and I don't know what to do with it."
    else:
        call howard_serata_abito
        return
    $ via_cg()
    $ howard_visite += 1
    if _passo <= 1:
        call ep2_d18_howard_tazze
    elif _passo == 2:
        call ep2_d18_howard_lampadina
    elif _passo == 3:
        call ep2_d26_howard_ragu
    elif _passo == 4:
        call ep2_d26_howard_tende
    elif _passo == 5:
        call ep3_howard_album
    else:
        call howard_pigiama_regalo
    $ via_cg()
    return


## Step 8: la richiesta del 37, portata a tavola. Sara può dire di no se esita (howard_abito_senza_esitare).
label howard_serata_abito:
    ## Chi arriva qui avendo rifiutato il 37 ha già sentito tutto il discorso sul programma e sul vestito.
    if fatto("ep3_d37_rifiuta_howard"):
        ho "You said another time. I told you I hold people to things. It's another time."
    else:
        ho "There was a programme on last night. All the old dances. The women in long gowns, coming down the stairs."
        ho "My mother had one good dress. I used to do the zip up for her, for weddings."
        ho "You went to a party on Sunday. A proper one. You must have worn something."
    if not howard_abito_senza_esitare():
        menu:
            sp "It's in the wardrobe, next door. It's only next door."
            "Show him.":
                pass
            "«I'm tired, Howard.»":
                s "I'm tired, Howard. You'll see it another time."
                ho "Another time. I'll hold you to it. I hold people to things."
                $ segna("ep3_d38_howard_serata", "tranquilla")
                $ interest("howard", 1, "Sara had dinner at Howard's.")
                $ via_cg()
                return
    s "Howard, it's in my wardrobe. Next door."
    ho "Then it's only next door."
    $ segna("ep3_d38_howard_serata", "gradino")
    $ interest("howard", 2, "Sara came round for dinner.")
    $ via_cg()
    $ howard_visite += 1
    call howard_abito_prova(dal_guardaroba=True)
    return


label howard_serata_camera:
    $ vai("casa_howard", "Howard's bedroom — 9 p.m.")
    $ ambiente(None)
    $ musica(None)
    $ cg("Howard's tidy bedroom in lamplight: an old radio the size of a small oven glowing green on the chest of drawers, Howard and Sara sitting on the edge of the bed with a cushion's width between them, both looking at the radio", "images/cg/ep3/d38_h3_radio.webp")
    n "The room is tidier than the rest of the flat. The bed is made with corners you could cut yourself on."
    n "The radio is the size of a small oven. It has a green light in it that breathes when people talk."
    n "{i}A lighthouse. A storm. A woman has come in out of the rain, and the keeper says there won't be a boat until the morning.{/i}"
    s "He's lying about the boat."
    ho "Do you think so?"
    s "He looked out of the window before he answered."
    ho "It's the radio, Sara. You can't see him look."
    s "I heard him."
    n "Howard turns the sound down a very little. He isn't smiling. He's thinking about that."
    $ _howard_pigiama_stasera = False
    n "She undoes the button at her waist when she thinks he isn't looking, and sits like someone with a ruler down her back."
    if howard_pigiama == "howard":
        ho "You can't be comfortable in that. You've got your own things here, you know. Second drawer."
    if howard_pigiama == "rifiutato":
        ho "Your pyjamas are still here. They never went anywhere. If you've changed your mind, I'd never say a word about it."
    ho "Only so you can sit properly. I'll stay here. I'll tell you what you miss."
    menu:
        sp "They're silk. I've been in these trousers since seven this morning."
        "«...Second drawer?»":
            $ _howard_pigiama_stasera = True
            $ interest("howard", 2, "Sara wore the silk pyjamas.")
            $ corruption(1, "Sara changed into silk at Howard's.")
        "«I'm all right as I am.»" (rifiuto_howard=True):
            $ howard_rifiuti_camera += 1
            $ segna("ep3_d38_howard_serata", "camera")
            ho "Of course you are."
            n "She stays to the end of the first act, and he sees her to the door, and the drawer stays shut."
    $ via_cg()
    if not _howard_pigiama_stasera:
        return
    $ howard_rifiuti_camera = 0
    $ howard_pigiama = "howard"
    $ sara_pigiama = True
    $ segna("sara_pigiama_indossato")
    $ vai("casa_howard", "Howard's bathroom — 9:30 p.m.")
    $ cg("Sara in front of Howard's small bathroom mirror in ivory silk pyjamas buttoned up to the collar, her hair down, looking at herself with a tired, surprised smile", "images/cg/ep3/d38_h4_bagno.webp")
    n "She changes in his bathroom, with the door locked, and folds her clothes on the edge of the bath."
    n "The silk is cold for one second, and then it isn't."
    sp "I look like somebody who lives here."
    sp "I look like somebody who's slept."
    $ via_cg()
    $ vai("casa_howard", "Howard's bedroom — 9:35 p.m.")
    $ cg("Howard sitting on the edge of his bed in striped flannel pyjamas buttoned right up to the chin, hands on his knees; Sara in ivory silk pyjamas holding on to the door frame, laughing helplessly", "images/cg/ep3/d38_h5_flanella.webp")
    n "When she comes back, Howard is in pyjamas too. Striped ones. Flannel. Buttoned all the way up to his chin."
    s "Howard!"
    ho "I didn't want you to feel you were the only one."
    n "She laughs so much she has to hold the door frame. He looks down at his own stripes, and then, carefully, he laughs as well."
    sp "It should be strange. It's like a school trip."
    ho "They fit you."
    s "They do."
    ho "Yes. I thought they would."
    n "They talk over the second act. About her book. About whether you can write a man you don't like."
    ho "You can. You only have to know what he wants."
    s "And if he won't say?"
    ho "Then he's waiting for her to ask."
    n "She rubs the back of her neck. The bed has no back to it, only a wall, and the wall is cold."
    ho "You could put your feet up. On top of the covers. That's all I mean. I've got my side and there's all of that one."
    menu:
        sp "Just till the end of the play. I'd like to know about the boat."
        "«Wake me if I miss the boat.»":
            $ segna("ep3_d38_howard_serata", "prima_notte")
            $ segna("ep3_d38_notte_howard")
            $ interest("howard", 1, "Sara lay down to hear the end of the play.")
            s "Wake me if I miss the boat."
            ho "I'll listen for both of us."
        "«If I lie down, I'll be gone.»" (rifiuto_howard=True):
            $ segna("ep3_d38_howard_serata", "camera")
            n "She listens to the end sitting up, changes back, and leaves the silk folded on his pillow without thinking about where she's put it."
    $ via_cg()
    if fatto("ep3_d38_notte_howard"):
        call howard_prima_notte
    return


## Si addormenta: stanchezza, nient'altro. Dopo, il punto di vista è di Howard; decide di non toccarla.
label howard_prima_notte:
    $ vai("casa_howard", "Howard's bedroom — 10:10 p.m.")
    $ cg("Seen from above in dim lamplight: Sara in ivory silk pyjamas asleep on her side on top of the blanket, one hand under her cheek; Howard sitting up very straight on the far side of the bed in striped flannel, a whole pillow between them", "images/cg/ep3/d38_h6_addormentata.webp")
    n "She lies on her side with one hand under her cheek. There's a whole pillow between them."
    s "He's going to say it. About the boat."
    ho "Give him time."
    s "...There was always a..."
    n "She doesn't finish. It's been a very long week, and it's finally found her lying down."
    call inizio_retroscena
    rs "Howard waits for the rest of the sentence. Then he understands that there isn't any."
    rs "He turns the radio down. He does it one notch at a time, so the silence won't wake her."
    rs "The silk rises and falls. He looks at her breasts, and for once he doesn't have to look away before she notices."
    rs "He thinks about his hand there. How warm the silk would be by now. He thinks about it for a long time."
    rs "No. It's too soon."
    rs "When he does, she'll be awake. She'll know whose hand it is. He'll smile at her, and she'll smile back."
    rs "So he leaves his hand on his own knee, and only practises the smile."
    call fine_retroscena
    $ via_cg()
    $ filmato("images/video/ep3/d38_v_howard_notte.webm")
    $ cg("Seen from above in dim lamplight: Sara in ivory silk pyjamas asleep on her side on top of the blanket, one hand under her cheek; Howard sitting up very straight on the far side of the bed in striped flannel, a whole pillow between them", "images/cg/ep3/d38_h6_addormentata.webp")
    call inizio_retroscena
    rs "11:52. Through the wall he can hear [nome_compagno] walking up and down with his shoes on. Then with his shoes off."
    ## La bugia sulla sedia la dice solo a chi non era mai stata in camera (howard_2_camera).
    if fatto("howard_2_camera"):
        rs "Howard gets up and sits in the chair by the window."
    else:
        rs "Howard gets up and sits in the chair by the window. He was lying about the chair."
    call fine_retroscena
    $ via_cg()
    return


## Il risveglio, giovedì 39, 6:45: lo chiama il giorno 39 al posto della colazione. Suspicion +0.
label howard_prima_notte_risveglio:
    $ vai("casa_howard", "Howard's bedroom — 6:45 a.m.")
    $ ambiente(None)
    $ musica("howard")
    $ cg("Grey early light in Howard's bedroom: Sara waking up in ivory silk pyjamas under a blanket that wasn't there last night, looking at the ceiling; Howard in his cardigan standing at the door with a cup", "images/cg/ep3/d39_h7_risveglio.webp")
    ho "Sara. Sara, my dear. It's morning."
    n "The ceiling has a crack in it shaped like a river. It isn't her ceiling."
    s "...What time is it?"
    ho "Quarter to seven. You'll be late for work."
    n "She sits up too fast. Silk. A blanket she doesn't remember. Howard in the doorway, dressed, with his hair combed."
    s "Oh God. Howard. I fell asleep. I fell asleep in your {i}bed{/i}."
    ho "You fell asleep on top of it. Like a cat. There's no law."
    s "Why didn't you wake me?"
    ho "I went before you did, I think. I woke up with the set still warm and a crick in my neck."
    $ via_cg()
    $ cg("Close-up of a bedside table in grey morning light: Sara's phone lying face down on the wood beside an old alarm clock", "images/cg/ep3/d39_h8_telefono.webp")
    n "Her phone is on the bedside table, face down. She never leaves it face down."
    n "{i}[nome_compagno], 11:44 p.m.: Home! The mountain was a trap. Still at Howard's? x{/i}"
    n "{i}Missed call, 11:52 p.m. Missed call, 12:05 a.m.{/i}"
    n "{i}[nome_compagno], 12:07 a.m.: You've fallen asleep on his sofa haven't you. Night. Save me a corner x{/i}"
    sp "He rang twice. I didn't hear it once."
    ho "Was that him? I'd have answered if I'd heard it. I'd have told him you were safe."
    n "He looks so sorry about it that she ends up patting his arm."
    s "It's fine. He's not cross. He wants a corner."
    s "How did it end? The play."
    ho "She stayed."
    n "Sara smiles at that, and goes to find her clothes."
    call inizio_retroscena
    rs "The boat came at dawn. It had been tied up there the whole night. She was gone before the keeper woke."
    rs "He didn't care for that ending."
    call fine_retroscena
    $ via_cg()
    $ vai("casa", "Home — 7 a.m.")
    $ musica("casa")
    $ cg("The kitchen in the early morning: Josh in his shirt and socks eating a cold corner of lasagna out of tin foil with his fingers; Sara in yesterday's clothes by the door, smiling", "images/cg/ep3/d39_h9_lasagna.webp")
    c "There she is. Did he snore?"
    s "I don't know. I was asleep before him. I think."
    c "I nearly knocked. Then I thought, he'll be in his vest, and I'll never be able to unsee it."
    c "He must've been made up. Somebody in the flat for once."
    n "[nome_compagno] opens the foil and eats the corner standing up, cold, with his eyes closed."
    sp "I didn't mention the pyjamas. He didn't ask."
    sp "They're back in the second drawer. I folded them myself."
    $ via_cg()
    return
