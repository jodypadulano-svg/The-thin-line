# Giorno 38 · mercoledì · «Somewhere Else Tonight» · scheda (15/12/2026)

**Stato: struttura e punti aperti decisi da Jody nel Q/A del 16/12/2026 (sezione «Decisioni del Q/A» in fondo). Battute approvate da Jody il 16/12/2026, qui, nelle sei schede delle serate e nelle [parti comuni](giorno38-parti-comuni-2026-12-16.md).** Struttura dal «Preventivo» del 13/12 ([decisioni.md](../decisioni.md), «Giorno 38 · Preventivo»), dalle regole del mercoledì ([mercoledì di Josh](mercoledi-di-josh-2026-11-25.md)), da Howard ([prima notte](../decisioni.md), 10/12), dal Q&A sul 37 (15/12) e dai giorni 39–42 già su `main` ([day-40-42](day-40-42-paul-darius-weekend.md), «Giorno 39 · Giovedì, esordio di Paul», «Giorni 40, 41 e 45», «Giorno 42»). **Nessun codice, nessuna CG, nessun commit** senza un nuovo via di Jody.

**Titolo:** «Somewhere Else Tonight» (dal Preventivo).

**Regola 0:** nessuna deroga al vademecum proposta. Punti sorvegliati:
- **A4** (nessuna descrizione nuova del seno nelle serate con Daniel, Simon, Howard, Jacob; i commenti restano di sguardo e di tono).
- **A5** (il quarto incontro con Jacob non riscrive il passato: Sara lo ha lasciato lei, perché la tradiva).
- **A6** (non entra in gioco il 38: nessuna scena con Hugo; **non riusare «Yes, Hugo.»** né il gesto di ordinare per lei: il gesto di Daniel a tavola è «Let her finish.», rivolto agli altri).
- **D2/D3** (Daniel non ha soggezione di nessuno; «Sara tiene testa a Daniel» è il complimento della padrona di casa, non una sua sconfitta).
- **F1/F2/F3 e visione §8** (Josh 27 anni; nessuna biografia nuova; scherza e viene tenuto fuori senza sentenza).
- **G2** (Joanie si accende se Sara parla di un altro: è il suo tratto, non una conseguenza che Sara debba accettare).
- **O1** (Howard 64 anni, 165 cm come Sara); **S1** (Simon 184 cm).
- **Visione §3, §5, §7** (ogni scelta di Sara è sua; Howard che guarda Sara dormire è una scena **già approvata il 10/12**: nessun contatto, lui decide di non toccarla; non è consenso a nuovi contatti).
- **Regole di lavoro §7** (nessuna parte intima in questa scheda; i baci sono vissuti con piacere da Sara quando li sceglie).

**Deroghe a decisioni precedenti (non al vademecum):** nessuna da me introdotta. Dove il Preventivo del 13/12 e una decisione più recente non coincidono ho seguito la più recente e lo dico qui: **(a)** il 37 Darius invita a voce davanti a [nome_compagno] (decisione del 15/12), quindi la «mattina scrive chi ha già vissuto il secondo» non vale per chi ha già accettato; **(b)** il Preventivo diceva «Darius può farlo a voce la sera del 37»: confermato; **(c)** la tabella delle uscite del 25/11 è superata dal Preventivo (già dichiarato lì).

**Abiti [PROPOSTA, da fissare con le inquadrature]:** giorno, camicetta e pantaloni da lavoro (non gli abiti del 37); sera secondo il contatto (vedi moduli); notte da Howard: il pigiama di seta di Howard (`howard_pigiama`).

Sigle: `n` narrazione, `sp` pensiero, `s` Sara, `c` Josh, `dr` Darius, `ch` Joanie, `ho` Howard, `rs` retroscena. Per gli altri parlanti uso il nome tra virgolette come nelle schede precedenti.

---

## 0. Dove siamo: che giorno è e a cosa si aggancia

**Mercoledì 38** ((38−1) % 7 = 2 → mercoledì, come vuole il controllo del Continuity Engine). È il **terzo mercoledì di D&D** (24, 31, 38; al 45 Josh non potrà andare alla presentazione perché ha D&D): Josh gioca da Mark, con Mark e gli amici della convention, **circa 19:30–23:30**. Sara resta a scrivere oppure esce di nascosto con chi ha preso appuntamento. *(Eccezioni: chi ha detto sì a Darius il 37 lo ha fatto davanti a Josh; da Joanie e da Howard Josh sa dov'è Sara.)*

### Ereditato dal 37 (flag letti)
| Flag / valore | Da dove | Cosa cambia il 38 |
|---|---|---|
| `ep3_d37_darius_invito` = "accettato" | 37 sera, a voce davanti a [nome_compagno] | l'appuntamento del 38 è già fissato: `amico`, terzo appuntamento di Darius; **nessun messaggio mattutino** di altri |
| `ep3_d37_darius_invito` = "aperto" | 37 sera | la mattina Darius riscrive insieme agli altri (vedi §1); la sera resta libera finché Sara non dice sì a qualcuno |
| `darius_appuntamento_2` (+ `ep3_d37_darius_viene`) | 31/37 | senza il secondo non c'è l'invito del 37; il 38 si gioca il prossimo mancante |
| `ep3_d37_tre_faccende`, `howard_visite` ≥ 8 | 37 sera | Howard ha una serata «piena»; chiede **per ultimo**, al rientro di Sara (vedi §3.1 bis) |
| `ep3_d37_visita_howard` / `ep3_d37_rifiuta_howard` | 37 | con il rifiuto Howard non chiede il 38; la visita del 37 vale come «visita pomeridiana della settimana» per la prenotazione col Complesso (regola 10/12) |
| `howard_pigiama` ("howard" / "sara" / "rifiutato" / "") | 32/34/37 | decide quale serata di Howard (prima notte / tranquilla / recupero) |
| `inchiesta_segretario_magnus`, `inchiesta_fotografo_magnus`, `inchiesta_prestito_nadia` | 36/37 | pista utile «il cerchio nero» e due infruttuose (vedi §2.1) |
| `ep3_d37_hugo_ordina`, `ep3_d37_hugo_pensiero` | 37 pranzo | **solo memoria di Sara** nei pensieri; nessuna scena con Hugo il 38 |
| `ep3_d37_darius_cena` ("josh"/"darius") | 37 cena | variante di due righe nella serata di Darius e nella notte di Josh |
| `paul_abilitato` | 33 | nessun Paul il 38; vedi §7 per il passaggio al 39 |

### Consegnato al 39–42
| Verso | Cosa passa dal 38 |
|---|---|
| **39 mattina** | chi ha pernottato **da Howard** (`ep3_d38_notte_howard`): il 39 «conserva il risveglio da lui e il rientro nel flusso lavorativo» (decisione 14/12): la scena della mattina dopo sta già nella scheda di Howard del 10/12, il 39 la chiama o la richiama; chi ha pernottato **da Joanie** (`ep3_d38_notte_joanie`): serve una riga di risveglio nel 39, non è scritta |
| **39 pomeriggio** | faccende da Howard: la rotazione riprende dalla n. 12 (la 37 è arrivata alla n. 11); **il 38 non dà faccende né visite pomeridiane**, per non confonderle con le serate (decisione 14/12) |
| **39 sera** | nessuna anticipazione di Paul; Josh propone l'uscita il 39 (decisione 14/12), **non** il 38 |
| **40/41** | Darius: il terzo appuntamento (lettura al microfono) fissa `ep3_d38_darius_lettura`; il 41 chiede che il rapporto con lui sia «abbastanza buono» per credergli: una buona serata il 38 lo aiuta (Interest Darius +2/+1). Chi sono i sette candidati al 45 dipende dai terzi appuntamenti vissuti |
| **42** | il confronto sul telefono con Suspicion alta: le uscite segrete del 38 (Corruption +1, rientro dopo le 23:30, Howard/Mark che vedono) **alimentano** quel punteggio; nessuna soglia nuova |
| **45** | la presentazione dell'autore è un evento a parte; la libreria del microfono aperto (Darius, 38) **non** deve essere la stessa del 45 né di quella del reading del 34 (è una libreria dell'usato dell'articolo del 29–30) |

---

## Punteggi della giornata

| Momento | Scelta | Effetto |
|---|---|---|
| Inchiesta | una sessione (qualunque azione) | Confidence +1 (regola in vigore) |
| Mattina, invito | accettare o rifiutare | **nessun punto** (Jody, 16/12): contano solo le scelte della serata |
| Mattina, Sara invita | invito mandato da Sara | **nessun punto** (Jody, 16/12; il 30 dava +1) |
| Pranzo con Jessica | nessuna scelta | nessun punto |
| Palestra (facoltativa) | una sessione | trazioni con Simon: elastico Simon +1, farsi sostenere Simon +2; variante generica senza punti Simon |
| Sera, ogni uscita | uscire con un contatto che non lo sa | Corruption +1 e un segreto (come il 31), **non** per Darius dopo l'invito a voce, **non** per Joanie e **non** per Howard (vedi sotto) |
| Daniel | terza uscita | tetto della serata **Interest +10**; vedi §3 |
| Darius | terza uscita | leggere (Confidence +1, Darius +2), far leggere a lui (+1), rifiutare (0) |
| Joanie | terza uscita | nessun punto fisso; Interest e flag secondo il modulo |
| Simon | terza uscita | tetto +10; bacio Simon +3, Corruption +2 |
| Jacob | quarta uscita | Interest ≥ 50 e Corruption ≥ 25: primo bacio (video); altrimenti fino al ballo |
| Howard | serata | Interest/Corruption come il modulo; **Suspicion +0** (decisione 10/12) |
| Magnus | libro | nessun punto, solo flag |
| Resta a casa | romanzo | Confidence +1 |
| Rientro dopo le 23:30 | — | Suspicion +2 (regola vigente) |

**Nessuna Suspicion fissa** nella giornata: arriva solo dalle regole del mercoledì (Howard che vede, Mark, rientro tardi). **Terrazzino:** c'è, ma senza nuovo step del fumo in faccia (Preventivo).

---

## Fasce

| Fascia | Ora | Cosa |
|---|---|---|
| mattina | 7:30 | colazione; messaggi / inviti (§1) |
| mattina | 9:00 | inchiesta (una sessione) **oppure** articolo con Barbara |
| lavoro | 10:45 | terrazzino (per tutti, senza step) |
| lavoro | prima di pranzo | Barbara (stagista) |
| pranzo | 13:00 | Jessica, in redazione, senza punti |
| lavoro | fine turno | Barbara (stagista); **Magnus: arriva il libro** nel tardo pomeriggio, **per tutti** |
| lavoro | 17:00 | ultima occasione per rispondere ai «ci penso» |
| sera | 17:45 | palestra, facoltativa |
| sera | ~18:45 | rientro: **Howard sul pianerottolo** (§3.1 bis) |
| sera | ~19:00 | Josh esce per il D&D |
| sera | 19:30–23:30 | l'appuntamento **oppure** il romanzo (col Complesso, se Sara è libera, sempre Howard) |
| notte | 23:30–00:00 | rientro; messaggio della persona dell'appuntamento; telefono (se Sara è a casa) |

---

## 1. Colazione · 7:30, e i messaggi del mattino

- n "Wednesday. The dice bag is already by the front door, with a bag of crisps balanced on top like a flag."
- c "Mark says tonight the elves finally reach the mountain."
- s "Is that good?"
- c "For the elves, no. For me, yes."
- *(con `ep3_d37_darius_invito` = "accettato")* c "Say hi to Darius. Don't let him make you read out loud."
- *(con `ep3_d37_darius_invito` = "accettato")* n "He says it like a joke. [nome_compagno] has no idea how well he has aimed."
- *(senza Darius accettato)* c "You'll be writing?"
- *(senza Darius accettato)* s "I'll be writing."
- *(con `ep3_d37_darius_cena` = "darius")* sp "He didn't say a word about the pans last night. He folded the tea towel, though, very small."

### I messaggi (solo se non c'è già un appuntamento fissato)
**Chi scrive:** chi ha già vissuto il **secondo appuntamento** (`<contatto>_appuntamento_2`, `jacob_incontro_3` per Jacob), con il percorso aperto. **I messaggi arrivano tutti insieme**: Sara li legge, poi sceglie. **Un solo sì**; chi riceve un no risponde con una riga nel suo stile. **Nessun punto** per sì e no (Jody, 16/12). **Howard non scrive la mattina.** Chi non scrive può essere invitato **da Sara** con le soglie di `ep3_d30_invitabili()` (Joanie 12, Darius 12, Daniel 24, Howard 14, Simon 16; Jacob solo se il primo incontro non è ancora vissuto), come il 30. Ognuno gioca **il prossimo appuntamento che manca** (primo, secondo o terzo; stessa logica di `ep3_d31_primo_appuntamento`).
- **Daniel:** "Dinner tonight. Friends of mine. They don't know anyone you know. You'll like that." *(DR)*
- **Darius** (se «Think about it» il 37): "Still on. Back room of the bookshop, half past seven. Bring nothing, I mean it."
- **Joanie:** "TONIGHT. Take-away. Nail varnish. A film neither of us will watch. Bring your toothbrush. Or don't, I have yours."
- **Simon:** "Tonight? I'll cook. You'll hold the spoon."
- **Howard:** non scrive. La sua battuta («I've made far too much of my mother's dish. It's only twenty steps.») passa al pianerottolo (§3.1 bis).
- **Jacob:** "I'm shutting early. There's something upstairs I want you to see."
- **Magnus:** non scrive (nessuna uscita, Preventivo).

Risposte: «Yes. Tonight.» (fissa l'appuntamento) / «Not tonight.» (nessun effetto) / «I'll think about it.» (nessun effetto, ripresentato alle 17:00 se non è stato fissato altro; senza un sì alle 17:00 la sera è libera).
Righe di chi riceve un sì o un no: [parti comuni](giorno38-parti-comuni-2026-12-16.md), §1.

---

## 2. La giornata di lavoro

### 2.1 Redazione · 9:00
**Con l'inchiesta: la sessione (una sola azione).** Stesse regole del 36 e del 37: una sessione, la risolutiva è sempre la prima mancante, le secondarie già offerte restano finché non si consumano. **Una pista utile e due infruttuose** (Jody, 16/12); battute nelle parti comuni, §2.

- **Utile · Dawn e il cerchio nero** (flag proposto `inchiesta_dawn_cerchio`, dal 38, richiede solo `inchiesta_dawn_cliente`): Dawn racconta che diversi uomini che sfruttavano le ragazze avevano lo stesso piccolo cerchio nero tatuato (Q40 del fascicolo). **Non richiede il fotografo del 37**: così ha una pista utile anche chi non ha chiamato il segretario il lunedì. Resta la regola della prima risolutiva mancante: chi ha ancora una pista precedente disponibile trova prima quella. **Sara non collega** il cerchio al polso di Greene (35), né il gioco lo suggerisce: lo fa solo il giocatore. Con `inchiesta_prestito_nadia` del 37 Dawn l'ha già sentita il giorno prima: variante d'apertura.
- **Infruttuosa · chi porta i fiori al lampione** (flag proposto `inchiesta_fiori_lampione`, richiede di aver visto il lampione): Sara pensa a un colpevole pentito; sono le donne della zona, a turno. Coerente col 24 («Different hands»).
- **Infruttuosa · la serratura cambiata** (flag proposto `inchiesta_serratura_nadia`): Nadia l'aveva fatta cambiare pochi giorni prima di morire; Sara pensa alla paura di qualcuno, ma le si era solo spezzata la chiave. Coordinare con lo sgombero del palazzo (`inchiesta_appartamento`).

Guardrail:
- niente nome «Rachel» in nessuna stringa visibile (resta «the girl»);
- nessun indizio sull'auto;
- l'inchiesta prosegue «senza salti» dalla progressione effettiva, non dalla data;
- il fotografo del 37 non viene richiamato (Magnus resta indiziato; la lettura accusatoria sbagliata è canone).

**Senza inchiesta: l'articolo con Barbara** *(Preventivo: «lavoro sull'articolo con Barbara»)*.
- n "Barbara has read the captions. She has drawn one line through the whole sheet and written {i}more of this{/i} beside the last caption."
- "Barbara" "Thirty lines, and the only one I believe is the one about who he was standing next to. Do that for the profile. Eight hundred words."
- sp "A profile. With my name on it. Eight hundred words, and nobody's pushing."
- *(con `ep3_d35_brindisi_merito`)* sp "Daniel would call that a first draft of a better life. I'm still deciding whether I liked hearing it."
- flag `ep3_d38_articolo`; nessun punto.

### 2.2 Terrazzino · 10:45
Per tutti, **senza nuovo step del fumo in faccia**; contatore delle pause +1 se Sara esce, `bimbo` invariato. Jessica e Roberta chiacchierano; Sara può fermarsi o tornare al lavoro. Riuso del modulo del 36 con un parametro `senza_fumo`; il rifiuto ordinario della sigaretta resta com'è. Battute nelle parti comuni, §3. Tema: Roberta e Jessica stuzzicano Sara sul fatto che il mercoledì la redazione si svuota «come per un'esercitazione antincendio». Nessun punto.

### 2.3 Barbara · prima di pranzo e fine turno
Come il 36/37: **stagista** `barbara_convocazione`, `barbara_gattina`, poi `barbara_fine_turno`; **non stagista** nulla. Le missioni 17 e 19 sono permesse (il 38 il pranzo è in redazione, `BARBARA_GIORNI_FUORI` non cambia).

### 2.4 Pranzo con Jessica · 13:00, cucina della redazione
**Senza punti.**
- n "Jessica has brought half a quiche and two forks, and the look of someone with news she's decided not to tell."
- "Jessica" "Wednesday. The one night of the week this office empties like a fire drill. Plans?"
- *(appuntamento con Darius o Joanie, non segreti)* s "Out for a bit. A friend."
- *(altri appuntamenti)* s "Writing. Same as always."
- *(altri appuntamenti)* sp "It's only half a lie. I'll write about it afterwards."
- *(nessun appuntamento)* s "Writing. Mostly."
- "Jessica" "Mostly is how all the good ones start."
- n "She slides the larger half of the quiche across without asking."

---

## 3. Sera · l'appuntamento modulare, oppure il romanzo

### 3.1 Palestra · 17:45 (facoltativa)
Menu come il 31: «Go to the gym.» / «Go home.» Una sola sessione, nessuna obbligatoria. **Livello 5 con Simon** (dopo lo stacco rumeno del 36) e **quinta variante generica «braccia e spalle»**: nuove, battute nelle parti comuni, §5. **Livello 5 = trazioni alla sbarra** (Jody, 16/12): con l'elastico Simon +1; lasciarsi sostenere per i fianchi da lui Simon +2. Richiama la lat machine del primo livello: la prima vera trazione mostra la strada fatta. Se l'appuntamento è con Simon, alla palestra Simon dice «Tonight. My place.» senza altro.

### 3.1 bis Howard sul pianerottolo · ~18:45 (Jody, 16/12)
Howard chiede **per ultimo**, così il Complesso non cancella gli inviti degli altri. Solo con il percorso di Howard aperto e senza il rifiuto del 37.
- **Sara ha già un appuntamento:** Howard non chiede niente; al massimo una battuta malinconica (parti comuni, §5.3).
- **Sara è libera, con il Complesso** (e la visita pomeridiana della settimana fatta, regola 10/12): la invita e lei **non può rifiutare**. Quindi non può restare a casa a scrivere: per evitarlo doveva uscire con qualcun altro.
- **Sara è libera, senza il Complesso:** la invita; accettare o «Not tonight, Howard.», nessun punto. Con il no resta il romanzo.

### 3.2 Josh esce · ~19:00
Riuso di `ep3_d31_josh_esce`: la borsa dei dadi, il bacio sulla fronte. Se l'appuntamento è con **Darius**, Joanie o **Howard**, Josh lo sa e lo dice affettuosamente; negli altri casi Sara dice che scriverà.

### 3.3 Il guscio comune (come `ep3_d31_uscita`, adattato)
- scelta dell'abito e **specchio** (orecchini come al 31: «Earrings. Not the good ones.»);
- **copertura di Joanie** (per i contatti che non sono Joanie/Howard e solo se Joanie ha Interest ≥ 12): messaggio «Cover for me tonight?», come il 31;
- **Corruption +1 e un segreto nel Diario** (`ep3_d38_uscita`), **non** per Darius dopo l'invito a voce (decisione 15/12, come il 31 per `amico`) **non** per Joanie (Josh sa dove è: «niente bugie né Suspicion», Preventivo) e **non** per Howard (Josh lo sa: Jody, 16/12);
- **Howard vede** (50%, non se esce con lui) e **Mark** (25%, se Sara non è coperta): come il 24 e il 31;
- poi la label del modulo.

### 3.4 I moduli (struttura già approvata il 13/12; battute nelle schede brevi, approvate il 16/12)
Ognuno gioca **il prossimo appuntamento che manca** (primo, secondo o terzo); le descrizioni sotto sono **del terzo**, tranne Jacob (quarto).

**A. Daniel · «A Different Life»** · [scheda breve, approvata](giorno38-daniel-a-different-life-2026-12-16.md) (terza uscita, modulare: **senza presumere i fatti del 35**; la casa sulla costa slitta a un'uscita successiva).
- Cena privata da amici di Daniel che non conoscono [nome_compagno]; lui la presenta solo per nome, la trattano come la sua compagna; la padrona di casa riconosce che Sara tiene testa a Daniel.
- «Come vi siete conosciuti?»: chiarire (0), lasciare l'equivoco (+1), alimentarlo (+3, Corruption +1). Quarta risposta «My boyfriend introduced us, actually.» solo dopo uno sfottò al 35 (`ep3_d35_sfotto`) o il rincaro del 31 (`ep3_d31_daniel_rincara`).
- **Gesto a tavola (Jody, 16/12):** qualcuno interrompe Sara; Daniel, senza alzare la voce: «Let her finish.» La tavola tace e ascolta lei. Il potere è rivolto agli altri e le fa spazio (D3), al contrario di Hugo il 37.
- Gli amici si chiamano **Eleanor e Victor**.
- Invito a casa sua senza pretesti, **anche a chi non l'ha mai baciato** (Jody, 16/12): Sara può dire di no senza perdere nulla; se accetta, lì può esserci il primo bacio con le soglie vigenti; la fotografia ricevuta dagli amici: «He'd probably be hurt» (Daniel cambia argomento) · «say we look nice» (+1) · «offer to take a better one» (+3, Corruption +1).
- Gioco degli aneddoti iniziato da Sara; messaggio affettuoso di [nome_compagno] dal D&D, **senza umiliazioni né scoperta**.
- «Where are you?» richiama il jazz club solo per chi ha vissuto quello scambio. **Tetto della serata: Interest +10.** La fotografia resta un aggancio futuro, senza effetti.
- **Intimità:** senza baci, possibile il primo (soglie vigenti); con baci, più romantico; con Interest ≥ 55 e Corruption ≥ 48, tappa 6b con scelta esplicita. **Mai la prima notte**, nemmeno oltre 65/55. Al saluto, solo se l'intimità è stata raggiunta: «Next time, Sara, I don't want you looking at the clock.»
- Flag: `ep3_d38_daniel_*` (conoscenza, foto, bacio). Video: se il primo bacio avviene qui, **filmato** (promemoria «Momenti importanti in video»).

**B. Darius · terza uscita** · [scheda breve, approvata](giorno38-darius-a-paragraph-2026-12-16.md) (solo amici, nessun quasi bacio): serata a microfono aperto nel retro di una libreria *(è la libreria del 37: «a thing at a bookshop, bring nothing»)*. **È una delle librerie dell'usato dell'articolo di Sara del 29–30** (Jody, 16/12): la libraia la riconosce, «You're the one who wrote about us.» **Verificato il 16/12:** l'articolo lo scrive solo chi non fa l'inchiesta; per gli altri la libraia riconosce la firma sul giornale (scheda breve). Poi il gioco delle facce; **lui ha iscritto Sara senza dirglielo**: leggere (Confidence +1, Darius +2), far leggere a lui (+1) o rifiutare (nessun effetto, non insiste). Poi pioggia, portone, un cappotto, patatine e un aggettivo criticato. A casa lei racconta tutto a [nome_compagno]. **La svolta: qualcuno oltre a lui l'ha trattata da scrittrice** (A3). Flag `ep3_d38_darius_lettura` ("leggere"/"lui"/"rifiuta"). Il 37 Darius ha detto «Wear something you can be looked at in»: Sara arriva in quell'abito.

**C. Joanie · terza uscita** · [scheda breve, approvata](giorno38-joanie-not-sorry-2026-12-16.md) (complicità, nessun bacio): Sara **resta a dormire**: pigiama prestato, cibo da asporto, smalto, un film che nessuna guarda. «Chi ti fa questo effetto?»: una persona con una storia in corso, [nome_compagno] o nessuno; Joanie si accende se Sara parla di un altro (G2) e cambia discorso se parla di lui. **Stesso letto; Sara resta sveglia a guardare Joanie senza capire perché** (confermato da Jody, 16/12; niente di fisico: qui è lei che guarda, da Howard è guardata). [nome_compagno] sa dov'è. Flag `ep3_d38_notte_joanie`. **Nessun accenno a Paul** (verità riservata ai giorni 39+).

**D. Simon · terza uscita** · [scheda breve, approvata](giorno38-simon-the-brave-one-2026-12-16.md) (il primo bacio si sposta dallo spogliatoio della mappa al **soggiorno di casa sua**):
- Maglietta bianca e grembiule («With you. Slightly different thing.»); assaggi a occhi chiusi a turno; foto di Simon magrissimo a scuola; progressi o potenziale secondo la frequenza in palestra: «stay healthy» (0), «getting stronger» (+2), «how far I can go» (+3). Partecipare al gioco: Simon +1. A cena Sara può chiedere di Joanie.
- Braccio di ferro, caduta sul tappeto; con Interest ≥ 50 e Corruption ≥ 15 lui si avvicina: lasciarsi baciare · «I saw you with Joanie.» (lui spiega come vive le cose; accettare: Simon +2, Corruption +1, e bacio; oppure tornare a casa) · fermarlo. Bacio: Simon +3, Corruption +2.
- **Sotto soglia** (Jody, 16/12): cadono, ridono, si rialzano e finiscono di cenare; Sara nota per un attimo quanto erano vicini.
- Dopo il bacio Sara lo ferma **sempre**; lui è sereno. Poi: «Just give me a little time» (+1, porta aperta) o «just friends» (palestra accessibile; **resta riapribile**: Simon non la cerca più in quel senso, deve fare Sara il passo). Tetto +10.
- «I saw you with Joanie» vale anche per chi al 17 si è allontanata subito; non va legata al flag dello sguardo. Dopo il 36 («Joanie e Simon nello studio di spinning») la frase è ancora più vera per chi ha guardato; per chi no resta il 17.
- Video: se il bacio avviene, **filmato** (memoria).

**E. Jacob · quarto incontro, «la stanza di sopra»** · [scheda breve, approvata](giorno38-jacob-the-room-upstairs-2026-12-16.md) (chi ha vissuto il terzo; chi no recupera il prossimo mancante): la stanza spoglia sopra il locale; la scatola di quegli anni con **un quaderno di Sara** (Jody, 16/12), rimasto lì quando lei fece le valigie in undici minuti, ancora chiuso con l'elastico: «I never read it.» Riprende la battuta di Joanie del 19 («You know who never once looked in your notebook?») e contrasta con Josh, che ha letto il manoscritto di nascosto; un ballo col jukebox; **con Interest ≥ 50 e Corruption ≥ 25 primo bacio** (lui la bacia, lei ricambia e si stacca; **video**), poi taxi, ed è lei a scrivergli o no. Senza soglie, fino al ballo. **A5:** nessuna riga che riscriva la fine (lei lo ha lasciato perché la tradiva).

**F. Howard · la serata** · [scheda breve, approvata](giorno38-howard-prima-notte-2026-12-16.md) *(si fissa al pianerottolo, §3.1 bis, o prima se lo invita Sara; è la «visita» del giorno: nessuna faccenda il 38)*
- **`howard_visite` ≤ 7:** il prossimo gradino mancante della scala, come al 32/34/37 (se manca lo step 8: l'abito dal guardaroba).
- **`howard_visite` ≥ 8 e `howard_pigiama` = "howard"** (pigiama accettato, lasciato da lui) **e Sara «in camera»** (la serata finisce a parlare in camera sua): **prima notte**, regole del 10/12. Howard propone il pigiama solo perché stia più comoda; Sara va in bagno a cambiarsi e lo ritrova anche lui in pigiama; chiacchierano; lui propone di continuare sdraiati, senza cattive intenzioni; Sara, distrutta, si addormenta; Howard la guarda dormire e sorride, è disturbante, **TUTTAVIA decide di non toccarla**: si deve sentire che la toccherà solo quando sarà lei a volerlo. **Per ora dorme soltanto, nient'altro.** **Aggiunta approvata (13/12):** squilla il telefono («Josh»), Howard lo lascia suonare, gira il telefono; la mattina dice di essersi addormentato. Josh crede che Sara abbia dormito da lui: Suspicion +0, nessuna bugia di Sara.
- **`howard_pigiama` = "sara"** (pigiama a casa propria) o **le altre condizioni non ci sono:** serata tranquilla col piatto di sua madre; al saluto lui chiede di portare il pigiama (solo se `howard_pigiama` = "sara").
- Prime note da fissare nel codice: `sara_pigiama_indossato` (oggi non esiste) diventa vera alla prima notte; i **tre rifiuti consecutivi** valgono solo in camera.
- Flag `ep3_d38_notte_howard`, `ep3_d38_howard_serata` ("prima_notte"/"tranquilla"/"gradino").
- Video: **V-H, Howard guarda Sara dormire**, **circa 45 s** (Jody, 16/12): Sara dorme, Howard la guarda, il telefono si illumina con «[nome_compagno]», lui lo gira, torna a guardarla e sorride. La mano resta ferma, nessun contatto.

**G. Magnus · nessuna uscita.** **Per tutti** (Jody, 16/12): il rapporto sul romanzo esiste in ogni partita (`ep2_d23_magnus_responso`, «I'd like to read the rest»). Con `magnus_libro_regalo` (la copia promessa in chat) una riga in più: Magnus ha mantenuto la parola. Nel tardo pomeriggio arriva un **libro antico con un segnalibro, la riga «Tell me what she should have done.» e il sigillo (la chiave)**; Sara lo legge stasera (**solo chi resta a casa**), rimanda o lo nasconde. **Nessun indizio dell'inchiesta.** Flag `ep3_d38_magnus_libro` ("letto"/"rimandato"/"nascosto"). Non compete con l'appuntamento: l'arrivo e la scelta sono una scena breve a fine turno; la lettura è a casa, la sera.

### 3.5 Chi resta a casa · il romanzo («Somewhere Else Tonight»)
Non disponibile col Complesso se la sera è libera (§3.1 bis). Riuso di `ep3_d31_romanzo` con la variante del Preventivo: **la protagonista prende un dettaglio della persona con cui Sara ha più confidenza**: tenere la pagina, cancellarla o cambiare il nome; [nome_compagno] chiede di leggere al ritorno e lei decide. **Confidence +1.** Flag `ep3_d38_romanzo`, `ep3_d38_romanzo_dettaglio`.

---

## 4. Notte · 23:30

Riuso di `ep3_d31_notte` e `ep3_d31_telefono`:
- rientro di Josh dal D&D (se Sara è a casa); se Sara è rientrata **dopo le 23:30**: Suspicion +2 e una scusa; Mark +2 (se non è coperta), Howard +3 (se l'ha vista);
- messaggio breve della persona dell'appuntamento (una riga, nessuna scelta), poi la sessione di telefono a minuti (23:30–00:00);
- **chi pernotta (Howard / Joanie): nessuna sessione di telefono** nella notte; il 39 apre con il risveglio (vedi §0);
- con Darius: scena di casa della sua scheda breve (§7), al posto del rientro comune.

**Telefono:** 23:30–00:00, «Go to sleep.» Nessuna finestra telefonica nuova approvata per il 38 (da conservare l'approvazione di Jody).

---

## Immagini (bozza)

| Blocco | Cosa | Riuso / nuovo |
|---|---|---|
| Colazione | Josh con la borsa dei dadi sul pavimento, i crisps in equilibrio | nuova (1) |
| Messaggi | Sara in ascensore col telefono, la anteprima dei messaggi | nuova (1) |
| Redazione senza inchiesta | Barbara con la sua riga sulle didascalie | nuova (1) |
| Inchiesta | Dawn e il cerchio nero; i fiori al lampione; la serratura | nuove (~3) |
| Terrazzino | riuso del 36 | riuso |
| Pranzo | Jessica col quiche | nuova (1) |
| Palestra | livello 5 Simon; quinta generica | nuove (4: classica/sexy) |
| Daniel | cena, foto, saluto | nuove (~6) + **video** se bacio |
| Darius | libreria, lettura, pioggia | nuove (~6) |
| Joanie | pigiama, smalto, letto | nuove (~6) |
| Simon | cucina, tappeto, soggiorno | nuove (~8) + **video** se bacio |
| Jacob | stanza sopra, scatola, ballo | nuove (~6) + **video** del primo bacio |
| Howard | pianerottolo, tavola, camera, pigiama | nuove (~6) + **V-H**, ~45 s |
| Magnus | libro, segnalibro, sigillo | nuove (~3) |
| Romanzo | riuso `d31_f1` | riuso |
| Notte | rientro | riuso |

Stima complessiva **~50–55 CG e 4 filmati** (Howard, e i baci di Daniel, Simon e Jacob): è il giorno più grosso finora. **Una scheda breve per ogni serata** (Jody, 16/12), approvata una alla volta prima del codice, in file separati da quello del giorno. Le inquadrature (`docs/prompt-immagini/inquadrature-giorno-38.md`) vengono dopo l'approvazione di questa scheda e di ciascuna scheda-modulo.

---

## Alla scrittura del codice

- `ep3_d37` chiama `ep3_d38` (oggi il 37 termina con `return`); `nuovo_giorno(38, "Somewhere Else Tonight")`, mercoledì; `debug_d38`; test `giorno38` (rami: inchiesta/senza; invito Darius accettato/aperto/rifiutato; un solo invito accettato; Howard al pianerottolo con sera occupata / libera col Complesso / libera senza; nessun appuntamento → romanzo; ogni contatto con primo/secondo/terzo; Howard prima notte/tranquilla/gradino; Magnus con e senza `magnus_libro_regalo`, lettura solo a casa); ledger `day-38`.
- Nuova variabile `ep2_d38_appuntamento` (come `ep2_d31_appuntamento`), generalizzare `ep3_d31_primo_appuntamento` in un helper `prossimo_appuntamento(k)` che restituisca 1, 2 o 3 (Jacob 4).
- `ep3_d30_invitabili()`: riuso con le stesse soglie; aggiungere `ep3_d38_scrivono()` per chi ha già vissuto il secondo.
- `BARBARA_GIORNI_FUORI`: **non** aggiungere il 38.
- `ep3_d36_terrazzino` con parametro `senza_fumo` (nessun `bimbo`, nessuno step).
- **Conteggio delle battute (soglia 120):** la soglia esclude i moduli esterni richiamati; il file del 38 conterrà sostanzialmente il guscio e probabilmente **resterà sotto 120**. L'avviso va dato a Jody a codice scritto; la decisione è sua.
- Josh in tutte le stringhe visibili come `[nome_compagno]`; nessun «Rachel»; nessun «Yes, Hugo.» nella giornata.
- **Revisione di coerenza di fine giornata (§11):** da una sessione nuova, percorso per percorso (orari, chi sa cosa, bivi, messa in scena, telefono). Il 38 ha bivi in ingresso da 36 e 37: leggere ogni salvataggio.
- Controlli prima del commit: `check.py --base main`, unittest del Continuity Engine, lint.

---

## Decisioni del Q/A (Jody, 16/12/2026)

1. **Howard chiede per ultimo**, al rientro di Sara, solo se la sera è libera. Con il Complesso lei non può rifiutare e non può restare a scrivere; un «ci penso» a Darius o ad altri non occupa la sera.
2. **Più inviti la mattina:** arrivano insieme, Sara ne sceglie uno; **nessun punto** per sì e no.
3. **Inchiesta:** pista utile Dawn e il cerchio nero, per chi ha già parlato con lei del cliente ricco, anche senza il fotografo del 37. Infruttuose: i fiori al lampione e la serratura cambiata (presentate nel Q/A, nessuna obiezione).
4. **Libro di Magnus: a tutti**, con una riga in più per chi gli aveva chiesto una copia; leggerlo la sera stessa solo se Sara resta a casa.
5. **Filmato di Howard:** circa 45 secondi, con il telefono che suona.
6. **Joanie:** stesso letto, Sara resta sveglia a guardarla; niente di fisico.
7. **Simon, livello 5:** trazioni alla sbarra.
8. **Libreria di Darius:** una di quelle dell'usato dell'articolo di Sara; il libraio la riconosce.
9. **Daniel a tavola:** «Let her finish.», rivolto agli altri. Amici: Eleanor e Victor (proposti nel Q/A, nessuna obiezione).
10. **Daniel, invito a casa:** anche a chi non l'ha mai baciato.
11. **Jacob, la scatola:** un quaderno di Sara, mai letto.
12. **Simon sotto soglia:** cadono, ridono, si rialzano.
13. **Metodo:** una scheda breve per ogni serata, a partire dalla prima notte di Howard.

**Non richiesto a Jody perché già deciso:** Josh propone l'uscita il 39, non il 38 (14/12); rientro dopo le 23:30, Suspicion +2 (regola vigente).

**Deroghe al vademecum:** nessuna.

## Cosa resta da fare

- Schede brevi delle serate, nell'ordine: Howard, Daniel, Darius, Joanie, Simon e Jacob: **tutte approvate il 16/12**.
- Battute del guscio della giornata: **scritte e approvate il 16/12** in [giorno38-parti-comuni](giorno38-parti-comuni-2026-12-16.md) (inviti, inchiesta, terrazzino, Magnus, palestra, pianerottolo, Josh che esce, romanzo), insieme alle battute di questa scheda.
- Risveglio da Joanie nel 39: scritto e approvato nella sua scheda (§6).
- Codice, test, ledger e brief NSFW: **scritti il 16/12** col via di Jody («Codice»).
- Da fare, ciascuno col via di Jody: inquadrature, CG e video; testi NSFW con LM Studio; revisione §11 in una sessione nuova.
- Il giorno 39 deve aprire con `howard_prima_notte_risveglio` o `joanie_risveglio` per chi ha dormito fuori.

---

## Stato

Scheda aggiornata il 16/12/2026 dopo il Q/A. Codice scritto il 16/12: `ep3_giorno38.rpy`, `terzi_appuntamenti.rpy`, `howard_prima_notte.rpy`, `jacob_incontro_4`. Test `giorno38`. **Nessuna CG, nessun video.** Revisione §11 non ancora fatta.
