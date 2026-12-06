# Giorno 27 · sabato · scheda (bozza 02/12/2026)

**Stato: approvata da Jody il 02/12 (Q&A riportato sotto e nel [registro](../decisioni.md)); codice scritto il 02/12 (`ep2_giorno27.rpy`); 15 CG fatte il 03/12.** Dove una riga qui sotto e il registro differiscono, vale il registro. Le righe **[APPROVATO]** vengono dalle [decisioni approvate del 27](../pianificazione/giorno_27_decisioni_approvate_2026-11-28.md) (28/11), dal [calendario 22–35](calendario-giorni22-35-2026-11-25.md), dal [piano del primo mese](../mese-1.md), dal registro (I13, Inchiesta 28/11, Giorno 26 02/12) e dal Q&A del 02/12. Nessun codice, CG o test.

**Regola 0:** nessuna riga di questa scheda deroga al vademecum. Punti da tenere d'occhio: G2 (Joanie in bagno), I13 (Mark non sa niente), A6 (Hugo chiede un favore, non dà un ordine perentorio).

Titolo: **«Double Exposure»** (il passato sovrapposto al presente: bilancio del mese, conoscente che la crede ancora con Jacob, Mark che rassicura Josh).

## Fatti in ingresso (Continuity Engine)

- **Data:** sabato 27, niente lavoro né sessione d'inchiesta (registro, Inchiesta 28/11). Domani 28 finale dell'Episodio 2 (vedi [scheda del 28](giorno28-scheda-2026-12-03.md); il confronto è spostato al 42, la villa verso il 65).
- **Dal 26 (`ep2_giorno26.rpy`):** Sara la sera da Joanie, Josh a casa con la pizza; il discorso di Hugo era un evento di lavoro con Samantha; SMS di Hugo «They stood up. Your words.» (`interest_hugo` +1 se ha risposto; «You listen. Good.» se `ep2_d25_hugo_obbedito`). Flag: `ep2_d31_appuntamento` (chiave del contatto o `None`), `ep2_d26_interesse_detto` (si/forse/no), `ep2_d26_foto_reazione` (nostalgia/presente), `ep2_d26_busta_detta_barbara`, `inchiesta_abbandonata`, `inchiesta_dawn_cliente` (casella 4), `ep2_d26_visita_howard` / `ep2_d26_rifiuta_howard`, `howard_visite`.
- **Dal 24:** `ep2_d24_appuntamento`, `ep2_d24_mark_parla` (Mark ha parlato a Josh, Susp +2), `ep2_d24_howard_dice` / `_tace`, `ep2_d24_tardi`. Se `ep2_d24_mark_parla`, la Suspicion di Josh è nata anche da una frase di Mark; il 27 Mark rassicura in buona fede (I13).
- **Dal 21:** `ep2_d21_detto_josh` / `ep2_d21_taciuto_josh` (Josh sa o non sa del rincontro con Jacob).
- **Simon e Joanie:** `ep2_d17_ha_guardato_joanie_simon`, `ep2_d25_visto_joanie_simon` / `_ha_guardato_`.
- **Percorsi:** `sara_stagista`, `complesso_crocerossina`, `sara_bad_girl`, `ep2_d22_inchiesta_accettata`, Interest dei contatti. Il ciondolo col **cuoricino d'oro** di Jessica è il seme del finale di Barbara (inquadrature del giorno 10; registro, missioni di Barbara).
- **Codice:** `corruption()` può scendere (minimo 0); `interest()` è limitato da `_limita`.

## Scaletta

### 1. Mattina · casa · manoscritto e bilancio
- **[APPROVATO 28/11]** Sara scrive il manoscritto, si ferma e ripensa all'ultimo mese con flash condizionali su CG già esistenti. Argomenti: Daniel (jazz club se progredito, altrimenti la festa a casa sua e l'arroganza verso Josh), Jacob, Simon, **Josh obbligatorio**, Barbara come persona **solo se stagista**, Roberta e Jessica (cosa è successo a Jessica, il cuoricino) per tutti, Magnus, inchiesta solo se intrapresa, Howard con variante crocerossina, Joanie con variante bad girl. **Esclusi** Hugo e Paul. Rinviata la riscrittura del manoscritto nel nuovo tono.
- **[APPROVATO 02/12] Forma:** una CG **nuova** di Sara pensierosa alla scrivania, poi **una CG già esistente per ogni persona pensata**, con le righe di pensiero di Sara (nessun giudizio del narratore). Josh **per ultimo**, poi la Corruption.
  - **Daniel «progredito»:** uscita del 24 con lui oppure Interest Daniel ≥ 25.
  - **Inchiesta:** solo pensiero, tre varianti (attiva / `inchiesta_abbandonata` / Dawn e il cliente facoltoso, senza nominare Magnus).
- **[APPROVATO 02/12] Scelta per ogni percorso** (gli otto: Simon, Jacob, Darius, Daniel, Joanie, Magnus, Howard, Barbara se stagista), **solo se** Interest verso quella persona **≥ 20** oppure Sara è uscita con lei il 24 o ha accettato il 31 (`ep2_d31_appuntamento`). Sotto soglia c'è solo il pensiero.
  - «Maybe I'm getting too close to [lui/lei].» → **Interest −10** verso quella persona.
  - Continuare a lasciarsi avvicinare → **Interest +1**.
  - **Howard con `complesso_crocerossina`:** il −10 è **grigio** (come i rifiuti del Complesso).
  - Roberta e Jessica non hanno un percorso: solo pensiero.
- **[APPROVATO 02/12, Jody dopo il codice] Riepilogo:** con almeno due persone valutate, CG del volto di Sara secondo quante sono (2 sorpresa · 3 mano sulla bocca · 4 mani sulle guance · 5+ fronte sulla scrivania), poi la riflessione: più passi indietro → si pente di essere stata un po' troppo disponibile; più avvicinamenti → le piace la nuova sé; pari → un po' tutte e due. Nessun numero. Viene prima dell'inchiesta e di Josh.
- **[APPROVATO 02/12] Josh, per ultimo:** il testo dipende dall'Interest verso Josh. Scelta: «I love him.» → **Josh +10** · «It's not like it used to be.» → nessun effetto, flag `ep2_d27_josh_non_come_prima`.
- **[APPROVATO 02/12] Corruption, chiusura allegorica:** CG nuova, **due Sare allo specchio del bagno**: quella in maglione crema e una Sara in nero, sicura, che le sorride. Sorridere anche lei → **Corruption +1** · spegnere la luce, «From now on I'm the good girl.» → **Corruption −10** (prima volta nel gioco; flag `ep2_d27_brava_ragazza`).
- **[APPROVATO 02/12] Hugo, dopo il bilancio** (calendario, nuovo 7): telefonata breve, Samantha vuole il testo del discorso per il bollettino interno della banca e il file ce l'ha Sara. «Send it to me. Not to Joshua, he'll lose it.» Sara lo manda. Nessuna scelta, nessun numero, nessun accenno all'SMS della notte.

### 2. Pomeriggio · la conoscenza del passato
- **[APPROVATO 28/11]** Sara incontra per caso una vecchia conoscenza comune sua e di Jacob, convinta che stiano ancora insieme. Sblocca un argomento telefonico temporaneo con Jacob, anche nel registro neutro; non determina l'interesse reale di Sara.
- **[APPROVATO 02/12]** **Tess**, personaggio funzionale, barista del locale dei concerti ai tempi della foto rock del 26; al **mercatino del sabato**, Sara sola che compra qualcosa per la serata.
  - «We broke up. Years ago.» → **Confidence +1** (`ep2_d27_tess_corretta`) · lasciar correre → nessun effetto (se `jacob_1_rivalutato`, Tess: «Tell him he still owes me for a jukebox.»). Con `ep2_d26_foto_reazione == "nostalgia"`, una riga di pensiero in più.
  - **Argomento telefonico** con Jacob (`ex`), dal 27 pomeriggio al 30 (prorogato il 03/12: il 28 niente telefono): raccontarlo ridendo → **Jacob +1** (`ep2_d27_detto_jacob`) · chiudere lì → nessun effetto. Se `ep2_d31_appuntamento == "ex"`, Jacob accenna a mercoledì.

### 3. Sera · uscita a quattro
- **[APPROVATO]** Sara, Josh, Joanie e Mark escono insieme; **Mark rassicura Josh** in buona fede (I13).
- **[APPROVATO 02/12]** **Bowling con pub** (abito casual del sabato da definire con le inquadrature).
  - Con Suspicion > 0: Mark «Trust her, man. Look at her. She's here.» → **Suspicion −3** automatico. Se `ep2_d24_mark_parla`, Mark si scusa con Josh per «quella cosa di mercoledì». Con Suspicion 0: solo chiacchiere.
  - **In bagno con Joanie** (G2): parlare d'altro → nessun effetto · raccontarle di Tess e di Jacob → **Joanie +2, Corruption +1** (`ep2_d27_bagno_racconta`). Se `ep2_d31_appuntamento` è fissato, Joanie lo nomina comunque, senza scelta.
  - **Simon e Joanie:** se Sara li ha visti (17 e/o 25), **solo una riga di pensiero** mentre Mark dice «trust»; il segreto resta per l'Episodio 3.
- **[APPROVATO 02/12] Notte:** rientro, Josh sereno; finestra telefonica **23:30–00:00** (`telefono_minuti_sessione`).

## Flag
- **Letti:** quelli dei fatti in ingresso.
- **Scritti:** `ep2_d27_josh_non_come_prima`, `ep2_d27_brava_ragazza`, `ep2_d27_tess_corretta`, `ep2_d27_detto_jacob`, `ep2_d27_bagno_racconta`; per le scelte del bilancio un flag per persona (es. `ep2_d27_troppo_vicina_<chiave>`), da fissare nel codice.

## Q&A di Jody (02/12)
1. **Hugo:** telefonata per il testo del discorso, dopo il bilancio.
2. **Bilancio:** CG pensierosa + una CG per persona; scelta −10 / +1 con Interest ≥ 20 o uscita (24/31), per tutti gli otto percorsi; Howard col Complesso: −10 grigio. Josh per ultimo: «I love him.» +10, «not like it used to be» nessun effetto. Specchio con due Sare: Corruption +1 o −10.
3. **Tess** al mercatino: Confidence +1 se la corregge; telefono Jacob +1.
4. **Uscita:** bowling, Susp −3 solo con Suspicion > 0, scuse di Mark nel ramo del 24.
5. **Bagno:** Tess e Jacob, Joanie +2, Corr +1.
6. **Simon e Joanie:** solo pensiero.
7. **Telefono** 23:30–00:00; titolo «Double Exposure».

## Note tecniche (dopo il via)
- File `game/episodio2/ep2_giorno27.rpy`, `call ep2_d27` in `ep2_flusso.rpy`, argomento Jacob in `tools/telefono` (rigenerare), preset `debug_d27`, test `giorno27`, inquadrature (nuove: Sara pensierosa, specchio, Tess, bowling, bagno, telefonata), ledger `day-27` e controlli del Continuity Engine prima del commit.
- Il −10 di Corruption e i −10 di Interest pesano sulle soglie del 28 e dell'Episodio 3 (`SOGLIA_CORRUPTION`, regola Interest ≥ giorno): verificarle quando si scrive il 28.
