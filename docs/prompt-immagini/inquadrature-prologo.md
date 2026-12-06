# Inquadrature del prologo d'apertura

Codice: `game/episodio1/ep1_prologo_apertura.rpy` (Jody, 05/12/2026). Il prologo si vede prima del giorno 1, dopo la scelta del nome del compagno.
**11 CG, 11 fatte (05/12).** Finché una CG manca, il gioco usa una CG dell'episodio 1 (presentazione) o il nero (flash-forward): nessun segnaposto.

## Come si lavora

Come nelle schede dei giorni: una immagine alla volta, riferimenti allegati in ordine, percentuale a ogni immagine, niente «adult» né «mature», 16:9 almeno 1344×768, `.webp` in `game/images/cg/prologo/`.

## Regole del flash-forward (P1–P5) — tutto allegorico (Jody, 05/12)

- **Nessun luogo, oggetto o momento reale del gioco**: niente porte, corridoi, telefoni, bicchieri, letti. Il giocatore non deve aspettarsi di arrivare a «quella» scena.
- **La linea sottile** del titolo è un tratto di matita sottilissimo sulla carta. **Dalla parte di Sara**: il mondo pastello, chiaro, tenero, appena accennato (una casetta, un giardino, colori tenui). **Dall'altra parte**: l'acquerello si fa intenso e senza forma (vinaccia, indaco, oro, magenta che sfumano e colano), nessuna figura riconoscibile.
- **Nessun'altra persona**, nemmeno accennata: gli otto percorsi restano tutti possibili.
- Sara a piedi nudi, in un semplice vestito chiaro e leggero, senza tempo; nessun anello.
- Fondo di carta bianca che si vede ai margini, come un foglio dipinto a metà; acquerello chiaro e arioso.

## CG

| Fatto | File | Cosa mostra | Allega, in quest'ordine | Riserva se manca |
|---|---|---|---|---|
| ✅ | `p01_linea.webp` | Campo lungo: Sara a piedi nudi su un foglio bianco; davanti ai suoi piedi una linea di matita sottilissima attraversa tutta l'immagine. Dietro di lei il mondo pastello appena accennato (casetta, giardino, colori tenui); oltre la linea il colore diventa intenso e senza forma | Sara | nero |
| ✅ | `p02_piedi.webp` | Dettaglio: le dita dei piedi nudi di Sara esattamente sulla linea di matita, che trema un poco; da un lato carta pallida, dall'altro il colore che arriva fino al bordo | Sara | nero |
| ✅ | `p03_colore.webp` | Sara di tre quarti, una mano stretta al petto, l'altra appena tesa: il colore dall'altra parte filtra oltre la linea come inchiostro nell'acqua e sfiora la punta delle sue dita | Sara | nero |
| ✅ | `p04_riflesso.webp` | Sara guarda in basso una pozza d'acqua sulla carta, proprio sulla linea: il suo riflesso è la stessa Sara, ma dipinta nei colori intensi dell'altra parte | Sara | nero |
| ✅ | `p05_sorriso.webp` | Primissimo piano di metà viso: una goccia di colore intenso le scivola sulla guancia pastello, e sulle sue labbra nasce un sorriso malizioso | Sara | nero |
| ✅ | `p06_casa.webp` | Mattina luminosa nella cucina di casa: Sara in maglione appoggiata al bancone con una tazza fra le mani, sorride; una pianta di basilico sul davanzale | `casa_cucina.webp`, Sara | `ep1/casa_cucina_base.webp` |
| ✅ | `p07_compagno.webp` | Sara e il compagno sul divano che ridono; lui con la camicia stirata male | `casa_soggiorno_sera.webp`, Sara, Josh | `ep1/d4_13_divano_josh.webp` |
| ✅ | `p08_joanie.webp` | Sara e Joanie al tavolino di un caffè, Joanie gesticola, Sara ride coprendosi la bocca | Sara, Joanie | `ep1/d2_15_joanie_sussurra.webp` |
| ✅ | `p09_lavoro.webp` | Sara alla scrivania della redazione vicino alla finestra, pile di bozze, la penna in bocca | `ep1/d1_03_scrivania.webp`, Sara | `ep1/d1_03_scrivania.webp` |
| ✅ | `p10_scrittura.webp` | Sera: Sara al portatile al tavolo di casa, piedi nudi sulla sedia, una tazza, guarda lo schermo con aria sognante | Sara | `ep1/d4_12_sara_scrive.webp` |
| ✅ | `p11_invito.webp` | Mattina: Sara nel corridoio di casa, sulla porta d'ingresso aperta, si volta verso chi guarda con sorriso complice e la mano tesa; camicetta bianca del giorno 1 | `ep1/d4_12_sara_scrive.webp` (corridoio), Sara | nero |

Riferimenti attori: Sara `Sara_ufficiale/Sara_character_sheet_ufficiale_v2.jpg` (per primo) + `sara_acquerello_riferimento_v2_capelli_mossi.webp`; Josh `Josh_ufficiale/Josh_character_sheet_ufficiale.webp`; Joanie `joanie_acquerello_riferimento.webp` (senza lentiggini).

## Voci (doppiaggio)

Il codice chiama `voce("prologo_NN")`: il file va in `game/audio/voce/prologo_NN.ogg` (o `.mp3`). Se manca, la battuta resta solo scritta. Voce di Sara: giovane donna, calda, intima, inglese; la 11 è maliziosa e divertita.

| File | Battuta |
|---|---|
| prologo_01 | There's a line. There always has been. Thin as a pencil stroke. |
| prologo_02 | I've lived my whole life on this side of it, and I have never once crossed it. I want that to be clear, if only to myself. |
| prologo_03 | On this side there's a man I love, and a life I chose. |
| prologo_04 | It isn't all turning out the way I hoped. I won't pretend it is. |
| prologo_05 | But that was never a reason. Not for me. |
| prologo_06 | I've watched other people step over it, and I always wondered how. How do you love someone, and step over anyway? |
| prologo_07 | I judged them. Quietly, every single time. |
| prologo_08 | And now the line is right here, under my feet. Nobody ever told me the other side had colours. |
| prologo_09 | Stay the woman I've always been. Or become the one I swore I'd never be. |
| prologo_10 | It's one step. That's all it is. One step. |
| prologo_11 | Oh, well... *(maliziosa)* |
| prologo_12 | Hi. I'm Sara. Sara Collins, twenty-seven, and this is my life. From the outside it isn't much to look at. I like it anyway. |
| prologo_13 | This is our flat. Too many stairs, a radiator that sings at night, and a kitchen just big enough for two people who like each other. |
| prologo_14 | And this is my boyfriend. He's kind, he's funny without trying, and he can't iron a shirt to save his life. *(doppiata senza nome; a schermo resta il nome scelto)* |
| prologo_15 | He's mine. We fit. |
| prologo_16 | This is Joanie, my best friend. Braver than me, louder than me, and convinced I need, quote, "a little more chaos". |
| prologo_17 | I keep telling her I'm fine with the amount I've got. |
| prologo_18 | This is where I work. A newspaper, a desk by the window, and the culture page. Page twenty-six, on a good day. It pays the rent. Mostly. |
| prologo_19 | And this is what I actually want. A novel. Mine. It's been stuck on the same door for a month, but one day I'm going to find out what's on the other side. |
| prologo_20 | So that's me. A man I love, a friend who drags me places, a job that pays the bills, and a story I haven't finished yet. |
| prologo_21 | For now, that's all there is. And honestly? It's enough. |
| prologo_22 | But nothing stays the same for ever, does it? |
| prologo_23 | Come with me. Let's find out where I end up. |

La battuta 14 è doppiata con «my boyfriend», quindi suona con qualunque nome scelto dal giocatore.
