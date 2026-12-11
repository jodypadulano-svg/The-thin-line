## Howard · step 7 della scala delle visite: il pigiama di seta (Jody, 10/12/2026). Riusabile, senza data.
## Regole: docs/decisioni.md («Step 8, il pigiama», ora step 7). Battute: giorno32-scheda-2026-12-10.md.
## howard_pigiama: "sara" (uscita 1, a casa di Sara), "howard" (uscita 2, da Howard, accettato),
## "rifiutato" (uscita 3, da Howard, non accettato). Il no di questa scena non conta per i tre rifiuti.
## sara_pigiama_indossato e il recupero in camera arrivano con le prime notti.

default howard_pigiama = ""
default sara_pigiama = False

label howard_pigiama_regalo:
    $ vai("casa_howard", "Howard's flat — Evening")
    $ ambiente("tv_howard")
    $ musica("howard")
    $ cg("Howard's table in lamplight: an opened parcel with ivory silk pyjamas in tissue paper, the brown wrapping folded into a neat square beside it", "images/cg/ep3/howard_pigiama_01_pacco.webp")
    n "There's a parcel on the table, already opened, its brown paper folded into a neat square."
    ho "I ordered pillowcases. This is what they sent me."
    n "He turns back the tissue. Ivory silk, with a narrow collar. A pair of women's pyjamas."
    s "Oh, Howard. They're beautiful."
    ho "I rang up. They don't want them back. «Keep them, sir.» What would I do with them? I'd look like a lampshade."
    $ via_cg()
    $ cg("Sara in a cream blouse and jeans holding an ivory silk pyjama top against herself by the shoulders, laughing, Howard behind her watching how exactly it fits", "images/cg/ep3/howard_pigiama_02_misura.webp")
    n "Sara laughs and holds the top up by its shoulders. It stops exactly where she does."
    s "They're my size."
    ho "Are they? Well. Fancy that."
    $ via_cg()
    call inizio_retroscena
    $ cg("Retroscena: Howard in his kitchen, closing a drawer over a tiny folded receipt, smiling to himself", "images/cg/ep3/howard_pigiama_03_scontrino.webp")
    rs "The receipt is in the kitchen drawer, folded very small. There were never any pillowcases. And he hadn't needed to guess the size."
    $ via_cg()
    call fine_retroscena
    $ cg("Howard's front room in lamplight: Howard holding the ivory silk pyjamas folded over both arms like something precious, eyes on his slippers, hopeful and a little ashamed; Sara in a cream blouse and jeans a step back by the table, arms loosely crossed, hesitating", "images/cg/ep3/howard_pigiama_04_offerta.webp")

    $ _pigiama_da_a = False
    if valore_interest("howard") > 50 and sara_corruption > 50:
        if fatto("howard_2_camera"):
            ho "When we talked so late the other night, you ran home so worried about the time."
        ho "I could keep them here for you. If it ever got late. You'd be more comfortable, and it's a long way home when you're tired."
        s "It's twenty steps."
        ho "They're long ones, at night."
        menu:
            sp "He's already folded one sleeve across, as if he were putting it to bed."
            "«Keep them here for me.»":
                jump howard_pigiama_da_howard
            "«I've got my own bed, Howard.»" (rifiuto_howard=True):
                $ _pigiama_da_a = True

    ho "Then you have them. Take them home. Silk shouldn't live with an old man."
    menu:
        sp "They really are lovely."
        "«Thank you. I'll take them.»":
            $ howard_pigiama = "sara"
            $ sara_pigiama = True
            n "She carries them across the landing in their tissue and puts them at the bottom of a drawer, under the jumpers."
            sp "A mix-up with a delivery. That's all it is. I don't know why I put jumpers on top."
            $ via_cg()
            return
        "«I can't accept them, Howard.»":
            if _pigiama_da_a:
                jump howard_pigiama_rifiutato
    ho "No. No, of course. Would you mind if they stayed here, then? In case you ever had to sleep here. Pipes burst. Keys get lost."
    menu:
        sp "He's looking at his slippers."
        "«All right. Just in case.»":
            jump howard_pigiama_da_howard
        "«I won't need them.»" (rifiuto_howard=True):
            jump howard_pigiama_rifiutato

label howard_pigiama_da_howard:
    $ howard_pigiama = "howard"
    $ sara_pigiama = True
    $ corruption(1, "Sara left a pair of pyjamas at Howard's.")
    n "He carries them down the hall on both arms. She hears a drawer open. He doesn't have to move anything out of it first."
    ho "There. Now there's something of yours here."
    if complesso_crocerossina:
        sp "Something of mine. It's only pyjamas. It's sweet, really."
    $ via_cg()
    return

label howard_pigiama_rifiutato:
    $ howard_pigiama = "rifiutato"
    $ sara_pigiama = False
    n "He folds them back into the tissue along the same creases, and closes the lid of the box."
    ho "They're not going anywhere. Neither am I."
    $ via_cg()
    return
