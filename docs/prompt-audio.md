# The Thin Line — Prompt dell'audio (musiche ed effetti)

Bozza di lavoro | 17 novembre 2026 · Musica generata con **Mureka** (piano con uso commerciale).

## Come si usano

- **Musiche:** su Mureka modalità **Instrumental** (niente voce), durata 1:30-2:30. Incolla il prompt nella descrizione dello stile. Genera 2-3 versioni e tieni quella che **riparte meglio dall'inizio** quando finisce (suonano in loop).
- **Effetti:** brevi (1-5 secondi) tranne gli ambienti (30-60 secondi, in loop). Se Mureka non li fa bene, vanno bene anche librerie con licenza commerciale o CC0.
- **Formato:** `.ogg` o `.mp3` (anche `.wav` per gli effetti). Il nome del file deve essere esattamente quello della tabella.
- **Dove salvarli:** `game/audio/musica/`, `game/audio/ambienti/`, `game/audio/suoni/`. Se un file manca, il gioco va avanti in silenzio.
- **Regola fissa:** niente melodie riconoscibili o «nello stile di» artisti o giochi reali.

---

## Musiche (`game/audio/musica/`)

| File | Dove suona | Stato |
|---|---|---|
| `tema_principale` | Menu iniziale | ✅ |
| `casa` | Casa: mattina e sera con Josh | ✅ |
| `redazione` | Redazione | ✅ |
| `barbara` | Quando entra Barbara | ✅ |
| `stranezza` | Roberta e Jessica | ✅ |
| `notte` | Notte, telefonata di Joanie | ✅ |
| `palestra` | Palestra (giorno 2) | ✅ |
| `ristorante` | Ristorante elegante, cena aziendale (giorno 3) | ✅ |
| `daniel` | Tema di Daniel: punzecchiature e brindisi (giorno 3) | ✅ |
| `aperitivo` | Cocktail bar, aperitivo con le colleghe (giorno 4) | ✅ |
| `howard` | Tema di Howard: il pianerottolo e la sua casa (giorni 5, 6, 9) | ✅ |
| `enoteca` | Wine bar con Joanie (giorno 5) | ✅ |
| `locale` | Il locale «The Lantern» il sabato sera, con Simon (giorno 6) | ✅ |
| `daniel_villa` | La festa nella villa di Daniel: sexy, lussuosa (giorno 13) | ✅ |
| `daniel_seduzione` | Daniel e Sara soli: la terrazza e la cerniera (giorno 13). **Canzone con voce femminile** | ✅ |
| `d13_11_cerniera.webm` | G13, filmato muto dopo il sì di Sara. La canzone prosegue nella versione a clic, anche scegliendo «Skip the scene». Nel videoclip la musica si ferma durante il menu e riprende dopo la scelta. | ✅ |
| `daniel_notte` | Il messaggio di Daniel all'1:12, chiusura dell'Episodio 1 (giorno 13) | ✅ |
| `chiusura_ep1` | Il montaggio dopo i titoli: un ritratto per ogni strada (giorno 13). **Canzone con voce femminile** | ✅ |
| `darius_caffe` | Giorno 14, caffè con Darius. Entra quando Darius si ricorda della porta del romanzo di Sara. | ✅ |
| `magnus` | Giorno 20, la casa editrice: l'incontro con Magnus. | ✅ |
| `the_wink` | Giorno 19, finale forzato «The Wink»: mesi dopo e cartello finale. | ✅ |
| `inchiesta` | Tema dell'inchiesta: dal giorno 22, l'incontro con Dawn al fiume; da riusare nelle scene dell'indagine. | ✅ |
| `jazz_club` | Giorno 24, Daniel al jazz club (prima e dopo lo spettacolo) | ✅ |
| `chiusura_ep2` | Giorno 28, montaggio finale dell'Episodio 2 e video del monitor. **Canzone con voce, non malinconica** (Jody, 03/12): «Episode II», 2:31, una volta sola, finisce durante il video | ✅ |
| `simon_coppia` | Giorno 25, montaggio del primo allenamento in coppia con Simon (5 CG + 2 video, circa 30 s). **Canzone disco/techno con voce femminile** (Jody, 28/11 e 01/12) | ✅ |
| `jacob_ricordi` | Jacob, incontro #1: il suo locale vuoto e i ricordi in seppia | ✅ |
| `film_howard` | Giorno 24, il vecchio melodramma in TV da Howard | ✅ |
| `muretto` | Giorno 24, Simon e gli hamburger sul muretto del fiume | ✅ |
| `disturbing_perfection` | Giorno 31, secondo appuntamento con Daniel: «Disturbing Perfection» di **Patty Ivory**, traccia 9 dell'album *Life in Watercolor* (cantante e brano inventati), nell'auto di Daniel; accompagna il video `d31_daniel_sguardi`. **Canzone con voce**, una volta sola (`loop=False`). File: `game/audio/musica/disturbing_perfection.ogg` (da Mureka, 4:08, OGG q4; generata il 10/12/2026 da Jody con Mureka, certificato di proprietà n. 176559296086017, PDF in Download di Jody e non nel repo perché contiene l'email personale; testo e stile in `riferimenti/scene/giorno31/d31_disturbing_perfection_mureka.txt`) | ✅ |

**tema_principale**
```
Instrumental main theme for a romantic drama visual novel. Gentle solo piano melody, warm and tender, slowly joined by soft strings; underneath, a subtle low cello note and a slightly dissonant chord that returns every few bars, hinting that something is about to go wrong. Bittersweet, intimate, cinematic but small. Slow tempo, around 70 BPM. No vocals. Ends so it can loop seamlessly.
```

**casa**
```
Instrumental warm acoustic background music for everyday life of a happy young couple at home. Fingerpicked acoustic guitar, soft piano, light brushed percussion, a little glockenspiel. Cozy, tender, morning coffee and evening lamplight feeling, gently happy, unhurried. Medium-slow tempo, around 85 BPM. No vocals. Background music for dialogue, not too busy. Seamless loop.
```

**redazione**
```
Instrumental light comedic jazz-pop for a busy small-town newspaper office. Pizzicato strings, upright bass, light jazz drums with brushes, playful clarinet and muted trumpet phrases, typewriter-like rhythmic feel. Lively, slightly chaotic, witty, everyday workplace comedy. Medium tempo, around 110 BPM. No vocals. Background music for dialogue. Seamless loop.
```

**barbara**
```
Instrumental theatrical, flamboyant comedic theme for a larger-than-life, loud, glamorous female boss making an entrance. Bold brass section, swaggering big-band swing, tuba bass line, cheeky trombone slides, cabaret piano, a strutting walking rhythm. Over-the-top, self-confident, funny and a bit intimidating. Medium tempo, around 100 BPM. No vocals. Seamless loop.
```

**stranezza**
```
Instrumental sweet but subtly unsettling music: a music box and celesta playing a cute, innocent melody that is very slightly out of tune, soft pastel synth pads, a faint detuned toy piano, gentle ticking. Everything seems lovely, but something is quietly wrong. Slow tempo, around 75 BPM. No vocals. Not horror, just uncanny sweetness. Seamless loop.
```

**notte**
```
Instrumental soft late-night piano, intimate and warm, a bedside lamp in a quiet apartment, light rain-like reverb, a few sustained warm pad chords, a hint of playful lightness. Calm, tender, a little sleepy. Slow tempo, around 65 BPM. No vocals. Seamless loop.
```

**palestra**
```
Instrumental upbeat modern pop workout music for a bright neighborhood gym. Punchy electronic drums, groovy bass, bright synth stabs, motivating and fun, a little flirty, not aggressive. Feel-good energy. Tempo around 120 BPM. No vocals. Background music for dialogue, mixed not too loud. Seamless loop.
```

**ristorante**
```
Instrumental elegant restaurant background music: a soft jazz piano trio with brushed drums and warm upright bass, discreet and refined, candlelit fine dining, a touch of expensive glamour. Calm, polished, a little intimidating. Slow-medium tempo, around 80 BPM. No vocals. Background music for dialogue, quiet and unobtrusive. Seamless loop.
```

**daniel**
```
Instrumental theme for a charming, arrogant, seductive powerful man: smooth slow jazz with a sly walking upright bass, muted trumpet, low velvety saxophone, a few sharp piano chords, finger snaps. Confident, playful, a little predatory, elegant and dangerous. Slow tempo, around 75 BPM. No vocals. Background music for dialogue. Seamless loop.
```

**aperitivo**
```
Instrumental lounge music for a cosy, slightly glamorous cocktail bar at golden hour: warm Rhodes electric piano, soft bossa-nova guitar, light brushed percussion, a sensual muted trumpet now and then. Relaxed, chic, a little seductive, with an undercurrent of intrigue. Tempo around 90 BPM. No vocals. Background music for dialogue, quiet and unobtrusive. Seamless loop.
```

**howard**
```
Instrumental theme for an awkward, lonely, slightly off neighbour: a slow, gentle waltz on an old upright piano that is a little out of tune, a soft clarinet carrying a sweet, innocent melody, and underneath a faint music-box figure with one note that keeps landing in the wrong place. Tender, clumsy, a little sad, quietly unsettling. Tempo around 80 BPM. No vocals. Background music for dialogue. Seamless loop.
```

**enoteca**
```
Instrumental background music for a small, warm, crowded neighbourhood wine bar at night: easy acoustic guitar, upright bass, light brushed drums, a little accordion now and then. Friendly, intimate, a bit playful, like two best friends gossiping over red wine. Tempo around 95 BPM. No vocals. Quiet and unobtrusive under dialogue. Seamless loop.
```

**locale**
```
Instrumental upbeat dance-pop track for a busy city bar on a Saturday night, heard from inside the room: punchy four-on-the-floor kick, warm funky bass, bright synth chords, handclaps, a catchy plucked synth hook, a little disco guitar. Fun, warm, carefree, makes you want to dance badly with your friends. Tempo around 118 BPM. No vocals. Mixed slightly muffled, as if from the bar's speakers, so dialogue stays clear. Seamless loop.
```

**daniel_villa** (Jody, 21/11: musiche molto sexy quando c'è Daniel)
```
Instrumental sultry, luxurious lounge music for an exclusive private party in a hillside villa at night: deep, slow house groove with a soft four-on-the-floor kick, a warm round bassline, breathy analog synth pads, a smoky tenor saxophone phrase now and then, sparse Rhodes chords, a hint of shimmering percussion. Sensual, rich, confident, seductive, a little dangerous: the sound of money and desire. Tempo around 100 BPM. No vocals. Background music for dialogue, warm and not too loud. Seamless loop.
```

**Tempi di `daniel_seduzione` (Jody, 22/11):** primo ritornello 0:49 · seconda strofa 1:18 · secondo ritornello 2:00 · ponte 2:29 · fine 3:39. Servono per il videoclip della terrazza col corsetto (video A, B, C e la cerniera).

**daniel_seduzione** — **canzone con voce** (Jody, 21/11: una ragazza dalla voce sexy che canta; non solo musica di sottofondo). Su Mureka modalità **Song** (non Instrumental), con il testo qui sotto nel campo dei testi. Durata 2:30-3:00. Mixare la voce un po' indietro: sotto ci sono i dialoghi.

Stile:
```
Slow, sultry neo-soul and late-night R&B ballad sung by a young woman with a low, breathy, husky, intimate voice, sung close to the microphone almost like a whisper, smoky and teasing. Deep slow heartbeat-like kick, velvety electric bass, warm Rhodes electric piano, a breathy low saxophone answering the voice, soft swelling strings in the chorus. Seductive, slow-burning, desire held back, almost unbearable closeness. Around 68 BPM. Ends softly so it can loop.
```

Testo (originale, scritto per il gioco):
```
[Verse 1]
Cold air on the terrace, city lights below
You said don't move, and I didn't, no
Your voice so close I can feel it on my skin
One more inch, and I let you in

[Chorus]
Slow, slow, take it slow
Every little tooth of the zipper you close
I should walk away, I should let you go
But slow, slow... I don't want you to know

[Verse 2]
He's inside laughing, I can hear him through the glass
I'm a good girl, baby, but this won't pass
You don't even touch me, and I'm already gone
Tell me how you knew it all along

[Chorus]
Slow, slow, take it slow
Every little tooth of the zipper you close
I should walk away, I should let you go
But slow, slow... I don't want you to know

[Bridge]
Just a whisper, just a kiss
Right below my ear, like this
And I tilt my head, I don't say a word
Some yeses never need to be heard

[Outro]
Slow... slow...
I don't want you to know
```

**daniel_notte**
```
Instrumental dark, minimal, seductive late-night music for a forbidden message arriving at 1 a.m.: a slow pulsing low synth bass like a heartbeat, soft muted piano notes in a minor key, a distant breathy saxophone, cold glassy pads, long silences between phrases. Intimate, tense, tempting, a little guilty, a cliffhanger feeling that keeps rising and never resolves. Slow tempo, around 60 BPM. No vocals. Seamless loop.
```

**chiusura_ep1** — **canzone con voce** (Jody, 21/11: voce femminile sexy e malinconica, sul montaggio finale dell'Episodio 1). Su Mureka modalità **Song**, durata 2:00-2:30. Qui non ci sono dialoghi sotto (solo poche righe): la voce può stare in primo piano.

Stile:
```
Slow, melancholic and sensual trip-hop ballad sung by a young woman with a low, breathy, smoky, bittersweet voice, intimate and a little haunted. Slow brushed drums with a deep, lazy beat, a warm round bass, a lonely piano motif, vinyl crackle, soft swelling strings and a distant muted trumpet in the bridge. Night, rain on the window, a city full of lit windows, every one of them a different life. Seductive and sad at the same time. Around 72 BPM. Ends on a long fading note.
```

Testo (originale, scritto per il gioco):
```
[Verse 1]
Lights on in every window
Somebody's waiting up for me
A key I never gave away
A name I swore I'd never see

[Chorus]
One life, so many doors
And every one of them says yours
I close my eyes, I smile, I lie
Good girl tonight... and not for long

[Verse 2]
Someone's counting out the hours
Someone's keeping all my things
Someone's laughing in the dark
Like he already knows the ending

[Chorus]
One life, so many doors
And every one of them says yours
I close my eyes, I smile, I lie
Good girl tonight... and not for long

[Bridge]
Don't wake me, don't wake me
I'm still deciding who I am
Don't save me, don't save me
I'm not lost... I'm just beginning

[Outro]
One life...
So many doors...
```


**inchiesta**
```
Instrumental quiet investigation theme for a watercolor drama visual novel, a young journalist meeting a frightened witness in secret. Soft muted piano playing a short questioning motif, low sustained cello, a pulsing double bass heartbeat, faint brushed snare, distant airy pads, a lonely clarinet answering the piano. Tense but tender and human, not horror, not action: melancholy, careful, watchful, a sense of a life that deserved more than four lines in the paper. Slow tempo, around 72 BPM. No vocals. Background music for dialogue. Seamless loop.
```

**simon_coppia** — **canzone con voce** (Jody, 28/11: disco/techno, ritmata ed energica; 01/12: con un testo significativo). Su Mureka modalità **Song**, con il testo qui sotto nel campo dei testi. Durata 2:00-2:30, in loop. Il montaggio dura circa 30 secondi e non ha dialoghi: la voce può stare in primo piano. Il **ritornello arriva subito**, dopo 4 battute, perché nel gioco si sente soprattutto l'inizio.

Stile:
```
Upbeat disco-techno pop song with a confident, warm female lead vocal, for a joyful training montage in a watercolor visual novel. Starts at full energy after a four-bar intro: driving four-on-the-floor kick, punchy claps, groovy funky disco bassline, bright plucked synth arpeggios, open hi-hats, filtered string stabs, a catchy rising synth hook. The voice is bright, a little breathless, playful and strong, never sultry. Euphoric, empowering, sweaty, fun, teamwork. Tempo around 124 BPM. Chorus first, early. Clean ending that loops back to the start.
```

Testo:
```
[Intro]
One, two, count with me

[Chorus]
You count mine, I count yours
Side by side across the floor
Every beat I'm finding more
Of the girl I'm training for

[Verse 1]
I used to hide in a T-shirt like a tent
Kept my eyes on the floor, wherever I went
Now the mirror looks back and I don't look away
I didn't come here to be looked at, I came here to stay

[Pre-Chorus]
Breathe in, breathe out
Hands on the bar, no doubt
It's heavy, and it's mine

[Chorus]
You count mine, I count yours
Side by side across the floor
Every beat I'm finding more
Of the girl I'm training for

[Verse 2]
Nobody lifts it for me, nobody holds the weight
You just stand where I can see you, and I set my own pace
Steel on my shoulders, fire in my chest
Didn't know I had it in me, now I won't settle for less

[Bridge]
Eight times I came back
Eight times I stayed
Every rep a little door
I open my own way

[Final Chorus]
You count mine, I count yours
Side by side across the floor
Every beat I'm finding more
Of the girl I'm training for
(One more, one more)
Of the girl I'm training for
```

**disturbing_perfection** — **canzone con voce** (Jody, 09/12): «Disturbing Perfection», Patty Ivory, dall'album *Life in Watercolor*. È la **traccia 9, quella che nessuno raggiunge** perché l'album sembra già perfetto alla traccia otto; per Sara è la preferita. **Piano e voce femminile bassa e vicina**, come se la cantante sedesse sul sedile dietro. Su Mureka modalità **Song**, testo qui sotto. Durata 2:30-3:00 (copre il tragitto e i semafori rossi del video), finisce piano. Voce un po' indietro nel mix: sotto ci sono i dialoghi. Nel gioco suona una volta sola e prosegue durante il video; **«Turn it up»** alza il volume, quindi niente picchi bruschi.

Stile:
```
Intimate, sparse piano ballad sung by a young woman with a low, warm, close-miked, slightly husky voice, almost spoken in the verses, as if she were sitting in the back seat of a car at night. Mostly solo felt-hammer piano, a single soft sustained string note entering in the second chorus, a very faint brushed shaker at the bridge, nothing else. Wistful, private, slightly uneasy beneath the calm: a beautiful thing that is too perfect to trust. Slow tempo, around 62 BPM. A cult album track, not a radio single. Ends softly on the piano with a long decay.
```

Testo **(PROPOSTA di Claude, da approvare o riscrivere: non è definitivo)**:
```
[Verse 1]
Everything fits, everything's kind
The door shuts softly the way that I like
Not one thing out of place tonight
And I keep listening for the crack in the light

[Pre-Chorus]
Who sews a seam this clean
Who paints a sky this still

[Chorus]
Disturbing perfection, stay a little longer
Disturbing perfection, don't let me look too near
You're the quiet in the middle of the storm I never asked for
And I'm afraid of how much I like it here

[Verse 2]
I know the words before you say them
I know the road before it bends
Somebody drew me a map of my own heart
And left the pencil lines to show the ends

[Chorus]
Disturbing perfection, stay a little longer
Disturbing perfection, don't let me look too near
You're the colour that runs down the page when it rains
And I'm learning to love it, smudge and all, right here

[Bridge]
(Track nine, track nine)
Nobody gets this far
Everyone leaves at the last good song
And I'm the only one left in the car

[Final Chorus, softly]
Disturbing perfection, stay a little longer
I won't ask you how you knew
Disturbing perfection, I'm not looking any nearer
I'll just let the song decide for two
```

---

## Video (`game/images/video/ep3/`)

| File | Dove | Stato |
|---|---|---|
| `d31_daniel_sguardi.webm` | Giorno 31, secondo appuntamento con Daniel, dopo la scelta «Turn it up» / «Listen in silence»: nell'auto, ai semafori rossi, con la canzone `disturbing_perfection`. Lo chiama `filmato(..., stop_music=False)`: la musica **non** si ferma. **Senza dialoghi.** | ✅ |
| `d31_bacio_daniel.webm` | Giorno 31, ramo del bacio a Daniel sotto casa: filmato di 40 s a 480p (Jody, 09/12), con audio proprio (ambiente e due battute), niente musica. Prompt in `riferimenti/scene/giorno31/d31_n7_bacio_video_prompt.txt`. Sostituisce le CG D7 e D8. | ✅ |
| `d31_lento_jacob.webm` | Giorno 31, incontro #2 con Jacob, ramo «Miss it. Badly.» con la scommessa: il lento nel locale vuoto, 15 s a 480p (Jody, 10/12), con audio proprio (lento strumentale dal jukebox), senza dialoghi. Prompt in `riferimenti/scene/giorno31/d31_j6_lento_video_prompt.txt`. Sostituisce la CG J6 e il suono `jukebox` in quel punto. | ✅ |

**d31_daniel_sguardi** — gioco di sguardi fra Sara e Daniel (idea di Jody, 09/12; durata e riprese sono una proposta di Claude), 1280×720 o 1344×768 come i video del 24, circa 15-20 secondi, **senza parlato**. Parte da `d31_n5_canzone.webp` (se Jody lo preferisce, l'immagine fissa è il primo fotogramma). Il video sostituisce soltanto lo scorrere della scena; l'audio è quello della canzone, che nel gioco continua da sola.

Prompt (per Mage, con riferimenti: Sara, Daniel, `auto_notte.webp`, `d31_n5_canzone.webp`):
```
Soft watercolor and visible graphite pencil animation, an intimate night drive inside Daniel's dark car. Medium two-shot from the back seat, warm dashboard glow, city lights sliding past the windows as soft golden streaks. Sara in the passenger seat, in a midnight-blue dress and a short black coat, her head resting lightly against the window. Daniel at the wheel in a dark suit without a tie, one hand on the wheel, calm and assured. The car slows and stops at a red light: the street light turns the car interior red. Slowly, Sara turns her head and looks at him; he turns and holds her gaze; neither looks away; a faint smile starts on her mouth, he answers with a barely visible lift of his eyebrow. The light turns green, the car moves, the lights streak again; at the next red light she looks at him first, he looks back a second longer, then he looks at the road and she looks down, smiling. No dialogue, no speech, no lip movement, no text, no logo. Slow, tender, charged with unspoken attraction. Painterly watercolor look throughout, 16:9.
```

Note (proposta): i due si guardano **solo** (nessun contatto fisico, nessun bacio: il bacio è più tardi, sotto casa, D7); Daniel guida sempre, non toglie mai le mani dal volante; il tempo del video deve lasciar finire la frase del narratore («At the red lights she looks at him…»).

## Ambienti in loop (`game/audio/ambienti/`)

| File | Prompt |
|---|---|
| `supermercato.mp3` | *Quiet neighbourhood supermarket on a Sunday afternoon, heard from the biscuit aisle. Low refrigeration hum, occasional soft footsteps and faint packaging rustle. No music, announcements or clear speech.* (G14, traccia inserita, 30 secondi) ✅ |
| `redazione` | *Busy open-plan newspaper office ambience: many keyboards typing, distant muffled conversations, a phone ringing far away, papers shuffling, a printer working. No clear words. Seamless loop, 45 seconds.* |
| `ristorante` | *Elegant restaurant ambience: soft murmur of many conversations, cutlery on porcelain plates, glasses touching, a waiter's quiet steps, a cork popping far away. No clear words. Seamless loop, 45 seconds.* |
| `bar` | *Cosy cocktail bar ambience: a small group of women laughing and chatting, ice in shaker, glasses clinking, a bartender working, soft background murmur. No clear words. Seamless loop, 45 seconds.* |
| `pioggia_auto` | *Inside a small car at night in the rain: steady rain drumming on the roof and windshield, windshield wipers swishing slowly, low engine hum, tires on a wet road. Seamless loop, 45 seconds.* |
| `ufficio` | *Quiet corporate open-plan office ambience: air conditioning hum, a few keyboards typing, a printer starting up far away, a phone ringing once in another room, muffled footsteps on carpet. No clear words. Seamless loop, 45 seconds.* |
| `enoteca` | *Small crowded wine bar ambience at night: lively murmur of friends talking and laughing, wine glasses clinking, a cork pulled, cutlery on small plates, soft acoustic music very far away. No clear words. Seamless loop, 45 seconds.* |
| `locale` | *Busy city bar on a Saturday night, without music: loud crowd murmur and laughter, people shouting their orders over the noise, glasses clinking, ice in a shaker, bottles opened, a cheer from a group of friends. No clear words, no music. Seamless loop, 45 seconds.* |
| `palestra` | *Gym weight room ambience: weights clanking on racks, a treadmill running, people breathing and exercising, muffled upbeat music far away, a dumbbell set down on rubber floor. No clear words. Seamless loop, 45 seconds.* |
| `fiume` | *Riverside park path on a sunny autumn afternoon: gentle flowing water, ducks quacking now and then, leaves rustling in a light breeze, distant children playing and a dog barking far away, footsteps on gravel. No clear words, no music. Seamless loop, 45 seconds.* |
| `tv_howard` | *An old television playing at low volume in a small, stuffy, closed living room: a muffled evening quiz show or news murmur, no clear words, faint canned laughter now and then, the hum of an old fridge, a clock ticking. Heard from across the room, dull and oppressive. No music. Seamless loop, 45 seconds.* (G9, casa di Howard) ✅ |
| `jazz_club` | Giorno 24: jazz club pieno prima dello spettacolo, brusio e bicchieri, senza musica (30 s) ✅ |
| `locale_chiuso` | Jacob #1: locale vuoto dopo la chiusura, frigoriferi, neon, jukebox acceso (30 s) ✅ |
| `caffe` | Giorno 24: caffè di fronte alla redazione, macchina dell'espresso, tazzine, campanello (30 s, picchi limitati) ✅ |
| `fiume_sera` | Giorno 24: lungofiume di notte, acqua, vento, traffico lontano, niente uccelli (30 s) ✅ |

## Effetti (`game/audio/suoni/`)

| File | Dove | Prompt |
|---|---|---|
| `sveglia` | G1, inizio | *Smartphone alarm, gentle marimba ringtone, two short rings, in a quiet bedroom.* |
| `rasoio` | G1, bagno | *Electric razor buzzing behind a bathroom door, slightly muffled, 3 seconds.* |
| `porta_sbattuta` | G1, entra Barbara | *Glass office door swung open hard and banging against the wall, in a large office.* |
| `tazza` | G1, cappuccino di Roberta | *Ceramic coffee cup placed on a wooden desk next to a keyboard.* |
| `macchinetta_caffe` | G1, Jessica | *Office coffee machine grinding and pouring into a paper cup, 4 seconds.* |
| `chiave_serratura` | G1, Josh rientra | *Key turning in an apartment door lock, door opening, keys dropped in a bowl.* |
| `sobbollire` | G1, risotto | *Risotto gently simmering in a pot, wooden spoon stirring, 4 seconds.* |
| `telefono_vibra` | G1 notte, G2 alle 17 | *Smartphone vibrating twice on a wooden surface.* |
| `notifica` | G2, messaggio di Josh | *Soft, pleasant phone message notification chime, single short tone.* |
| `armadietto` | G2, spogliatoio | *Metal gym locker door opened and closed, in a tiled locker room.* |
| `rossetto` | G3, bagno con Emma | *Lipstick tube cap pulled off with a soft click, then closed again, in a quiet marble bathroom.* |
| `calici` | G3, il brindisi | *Several crystal champagne glasses clinking together in a toast at a dinner table, light applause.* |
| `portiera_auto` | G3, in auto | *Car door closing with a soft thud, seatbelt clicking, engine starting, in the rain.* |
| `chiavi_ciotola` | G5, Sara prende le chiavi dalla ciotola | *A bunch of house keys picked up from a ceramic bowl on a wooden cabinet, a short jingle, quiet hallway.* |
| `accendino` | G4, il fumo fuori dal bar | *A lighter flicked twice outdoors at night, the second time it catches, a soft first inhale.* |
| `citofono` | G7, arriva Darius | *Old apartment intercom buzzer pressed twice, then once more for a long time, heard from inside the flat.* |
| `citofono_sara` | G8 e G10, Sara rientra da sola | Due squilli brevi ricavati dal primo squillo di `citofono`, separati da 0,23 secondi. |
| `chiamata_uscita` | G9, Sara chiama Josh dal pianerottolo | Cinque squilli a 425 Hz, ciascuno di 0,76 secondi. Se si avanza prima, il suono si interrompe alla risposta. |
| `bussare` | G11, Josh bussa alla porta verde di Howard | Due colpi sintetici ravvicinati sul legno, 0,6 secondi. La serratura si sente solo alla porta di casa. |
| `dadi` | G24, Josh esce | *Dadi da gioco in un sacchetto di stoffa, lo zaino chiuso con la zip.* ✅ |
| `jukebox` | Jacob #1 | *Moneta in un vecchio jukebox, il braccio meccanico, il disco che cade, crepitio della puntina.* ✅ |
| `applausi_jazz` | G24, fine della canzone | *Applauso caldo di una trentina di persone in un piccolo club.* ✅ |
| `carta_hamburger` | G24, Simon | *Sacchetto di carta e hamburger scartato all'aperto.* ✅ |
| `serranda` | Jacob #1, uscita | *Serranda metallica abbassata a mano, il colpo finale, il lucchetto.* ✅ |
| `gemito_sara` | G28, culmine di Sara da sola (con la CG F2b) | *A young woman's breathy moan of pleasure, rising and catching, ending in a short delighted cry that melts into a soft breathless laugh. Intimate, close, warm, joyful, no words, no music, 3 seconds.* (Jody 04/12) ✅ |


## Giorno 35 «Friends Who Stay» (13/12/2026, bozze da approvare)

Il sonoro dei video lo mettiamo noi: le clip escono dai generatori **senza audio** (Jody, 13/12). Servono due brani nuovi, entrambi su Mureka.

**daniel_ricevimento** ✅ (fatta da Jody con Mureka il 13/12/2026, «Secret Garden», 3:12, OGG q4 in `game/audio/musica/daniel_ricevimento.ogg`; certificato di proprietà, opera n. 177094969524225: il PDF resta in Download di Jody e non nel repo perché contiene l'email personale) — **canzone con voce** (voce femminile sexy come le altre canzoni di Daniel, Jody 21/11), per i video del bacio in giardino V1, V2, V3. Non diegetica: cresce senza interrompersi, nel filmato non si ferma (`filmato(..., stop_music=False)`) e il gioco la lascia andare finché arriva la voce dalla terrazza. Modalità **Song**, durata 2:30-3:00, la voce un po' indietro (sotto ci sono i dialoghi). Il testo è originale; la prima strofa è la bozza già nella scheda del giorno 35.

Stile:
```
Slow, tender and sultry dream-pop and late-night soul ballad sung by a young woman with a warm, low, breathy, intimate voice, close to the microphone, almost whispered, a little shy and a little dangerous. Soft heartbeat-like kick, velvety bass, warm Rhodes piano, glassy guitar swells, a distant string pad that keeps rising and never stops. Night garden after a party, a far-away murmur of voices, the feeling of a secret kiss behind a hedge. Slow tempo, around 66 BPM. Ends on a long fading breath.
```

Testo (originale, scritto per il gioco):
```
[Verse 1]
Say it quiet, say it slow
I've been learning how to wait
Every room is full of faces
You're the only one I'd take

[Pre-Chorus]
Past the hedge the whole world hums
Let it hum, I'm not afraid

[Chorus]
One more breath and then I'll turn you
Back into the light and day
But right here, in the dark and the green
Nobody's watching, nobody's seen

[Verse 2]
Your voice is low, your hands are sure
I forget the name I came in with
Every clock out there can count the hour
I'll be late and I'll call it a gift

[Chorus]
One more breath and then I'll turn you
Back into the light and day
But right here, in the dark and the green
Nobody's watching, nobody's seen

[Bridge]
Someone's calling from the stairs
Let them call, let them call

[Outro]
Say it quiet... say it slow...
```

**valzer_ballo** ✅ (fatto da Jody con Mureka il 13/12/2026, «Valzer with Daniel», 3:02, OGG q4 in `game/audio/musica/valzer_ballo.ogg`; certificato di proprietà, opera n. 177094709739521: il PDF resta in Download di Jody e non nel repo perché contiene l'email personale) — strumentale (Jody, 13/12: il sonoro del filmato del ballo lo mettiamo noi). Valzer **diegetico** suonato dal piccolo ensemble d'archi e dal pianoforte a coda del salone: va bene sotto tutti e tre i balli (Josh, Daniel, Magnus) e sotto il filmato muto di 28 s. Modalità **Instrumental**, durata 1:30-2:00, loop senza stacchi.
```
Instrumental elegant slow Viennese waltz in 3/4 for a small string ensemble (two violins, viola, cello) and a grand piano, played live in a ballroom: warm, unhurried, romantic and a little sensual, a graceful rising melody, rubato swells, soft pizzicato on the off beats, a tender piano figure under the strings. Gold chandeliers, polished parquet, a distant murmur of a party. Slow tempo, around 84 BPM. Seamless loop, no vocals, no drums.
```
Nel codice (solo dopo l'ok di Jody): `ep3_d35_ballo` oggi parte con `daniel_villa`; con `valzer_ballo` il filmato andrebbe chiamato con `stop_music=False`, così il valzer continua da solo sotto il video.

**simon_bacio** ✅ (fatta da Jody con Mureka il 18/12/2026, «Simon Kiss», 4:41, OGG q4 in `game/audio/musica/simon_bacio.ogg`; certificato di proprietà, opera n. 178010762510337: il PDF resta in Download di Jody e non nel repo perché contiene l'email personale) — **canzone con voce**, rock erotico/blues-rock. Giorno 38, bacio di Simon: parte prima del video V-S1 (`musica("simon_bacio", dissolvenza=1.5)`, poi `filmato(..., stop_music=False)`) e scorre sotto il video (43 s); al cambio di scena `musica("simon_coppia")` la sostituisce in dissolvenza.

**daniel_wins** ✅ (fatta da Jody con Mureka il 18/12/2026, «Daniel Wins» / «I Let You Win», 3:43, OGG q4 in `game/audio/musica/daniel_wins.ogg`; certificato di proprietà, opera n. 178010947059713: il PDF resta in Download di Jody e non nel repo perché contiene l'email personale) — **canzone con voce**, electro-tango scuro, per Daniel (erotica, diversa dalle altre). Collegata (18/12) a V-D2, `appuntamento3_daniel_tocco`, al posto di `daniel_seduzione`.
