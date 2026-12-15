## Howard · step 8 della scala delle visite: Sara prova un abito elegante davanti a lui (Jody, 12/12/2026).
## Riusabile, senza data. Regole: docs/decisioni.md («Giorno 34 · Q&A sulla giornata»).
## Battute: docs/narrative/giorno34-scheda-2026-12-12.md. Il 34 l'abito è quello appena comprato (abito_gala);
## Dal 37 (scheda del giorno 37) l'abito viene dal guardaroba di Sara: dal_guardaroba=True cambia intestazione,
## CG del bagno e dell'uscita e le righe legate al negozio; l'introduzione la scrive il giorno che chiama.
## Chi chiama aggiorna howard_visite; questo modulo assegna i punti e il flag.

## "" finché Sara non sceglie l'abito del gala il 34; poi "azzurro" (sobrio) o "nero" (audace).
default abito_gala = ""

init python:
    def howard_abito_senza_esitare():
        """Con la Crocerossina o con Interest Howard sopra 45 Sara entra senza pensarci."""
        return bool(store.complesso_crocerossina) or valore_interest("howard") > 45

label howard_abito_prova(dal_guardaroba=False):
    if dal_guardaroba:
        $ vai("casa_howard", "Howard's flat — Evening")
    else:
        $ vai("casa_howard", "Howard's flat — Saturday, 1 p.m.")
    $ ambiente(None)
    $ musica("howard")
    if dal_guardaroba:
        $ cg("Howard's tiny old bathroom: the bare bulb lit overhead, a long gown on a wooden hanger hooked over the back of the door, Sara in a cream blouse and jeans reflected in the small mirror smoothing her hair", "images/cg/ep3/d37_h0_bagno.webp")
    else:
        $ cg("Howard's tiny old bathroom: the bare bulb lit overhead, a long gown in a tissue-paper bag hanging from the back of the door, Sara in a soft jumper and jeans reflected in the small mirror smoothing her hair", "images/cg/ep3/d34_h0_bagno.webp")
    n "She changes in his bathroom, under the bulb she put in for him. It still works. He mentions it every time."
    $ via_cg()
    if abito_gala == "nero":
        $ filmato("images/video/ep3/d34_v1_howard_sfilata.webm", stop_music=False)
        $ cg("Howard's cluttered front room in daylight: Sara in a long, body-hugging black jersey gown with a high halter neck, bare shoulders and two extremely high side slits, walking slowly across the room; Howard in his armchair in his cardigan, hands on his knees, eyes fixed on her chest", "images/cg/ep3/d34_h2_howard_nero.webp")
        n "She walks the length of his front room and back. It's eight steps. It feels like more."
        n "Howard doesn't say anything for a long time. His eyes don't go to the slits. They go somewhere higher and stay there."
        ho "Well. Well, now."
        if dal_guardaroba:
            sp "Magnus's guests looked at me like that on Sunday. Only they looked away when I caught them."
        else:
            sp "He's looking at me the way the assistant did. Only he doesn't look away."
        n "She ought to mind. She notices that she's waiting to mind, and that it isn't coming."
        if complesso_crocerossina:
            ho "Once more. For an old man."
            n "She does it once more."
        $ interest("howard", 3, "Sara showed Howard her black gala dress.")
        $ corruption(1, "Sara walked up and down Howard's front room in the black dress.")
    else:
        $ cg("Howard's cluttered front room in daylight: Sara standing in the middle of the room in a pale powder-blue floor-length gown with a square neckline and ruffled bell sleeves, a little self-conscious; Howard in his armchair in his cardigan, hands on his knees, gazing up at her", "images/cg/ep3/d34_h1_howard_azzurro.webp")
        ho "Like the films on a Sunday afternoon. The ones where the girl comes down the stairs."
        s "There aren't any stairs, Howard."
        ho "There are in my head."
        n "He makes her turn round once. Then he asks for a second turn, slowly, so he can see the sleeves."
        if dal_guardaroba:
            sp "Two hundred people saw it on Sunday. Somehow this is the one that counts."
        else:
            sp "[nome_compagno] hasn't even seen it yet. Howard has. That's a funny thing to think."
        $ interest("howard", 2, "Sara showed Howard her gala dress.")
    $ segna("howard_abito_fatto")
    $ via_cg()
    if dal_guardaroba:
        $ cg("Howard's front door on the landing in the evening: Howard in his cardigan holding the door wide with a small old-fashioned bow, as if it were a car door; Sara stepping out in a cream blouse and jeans, the long gown folded over her arm on its hanger, smiling", "images/cg/ep3/d37_h3_uscita.webp")
        n "She changes back, folds the dress over her arm, and lets herself out. Howard holds the door as if it were a car."
    else:
        $ cg("Howard's front door on the landing: Howard in his cardigan holding the door wide with a small old-fashioned bow, as if it were a car door; Sara stepping out in a soft jumper and jeans, a tall shop bag in her hand, smiling", "images/cg/ep3/d34_h3_uscita.webp")
        n "She changes back, folds the dress into its tissue the way the shop did, and lets herself out. Howard holds the door as if it were a car."
    $ via_cg()
    call inizio_retroscena
    $ cg("Howard's cluttered front room in the evening, empty of anyone but him: Howard sitting alone in his armchair in his cardigan, hands on his knees, staring at the spot in the middle of the rug where Sara stood; the bathroom door ajar behind him with the bulb glowing", "images/cg/ep3/d34_h4_retroscena.webp")
    rs "Howard sits in the chair for a long time after she's gone. Then he goes into the bathroom and stands under the bulb."
    $ via_cg()
    call fine_retroscena
    return
