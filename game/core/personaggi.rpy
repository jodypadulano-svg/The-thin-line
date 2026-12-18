## =============================================================================
## PERSONAGGI
## =============================================================================
## Colori dei nomi provvisori. Quando arriveranno gli sprite, si aggiunge
## `image="sara"` ecc. per le side image o le espressioni.

## Sara parla.
define s = Character("Sara", color="#e8a3b8")
## Sara pensa: corsivo, tra parentesi, senza nome (il gioco è dal suo punto di vista).
define sp = Character(None, what_italic=True, what_color="#d9c8d0", what_prefix="(", what_suffix=")")

## Il compagno: il nome lo sceglie il giocatore.
define c = Character("[nome_compagno]", color="#8fb3e0")

define ch = Character("Joanie", color="#f0c674")
define si = Character("Simon", color="#7fd1a8")
define da = Character("Daniel", color="#c9a0ff")
define ho = Character("Howard", color="#b5a48a")
define dr = Character("Darius", color="#e0a96d")
define ed = Character("Magnus", color="#d4b483")
define ba = Character("Barbara", color="#e07fb0")
define ro = Character("Roberta", color="#d9a3c7")
define je = Character("Jessica", color="#f2b5d4")
define jacob = Character("Jacob", color="#e0a07f")
define hugo = Character("Hugo", color="#c1a692")
define samantha = Character("Samantha", color="#e6b6a0")
define sally = Character("Sally", color="#d5a6b8")
define andrew = Character("Andrew", color="#aab9c3")
## Paul Kerrigan (giorno 39): `pa`, non `p`, per non scontrarsi con le variabili locali.
define pa = Character("Paul", color="#6fc3c9")
## Personaggio funzionale (giorno 3): moglie di un collega del compagno.
define em = Character("Emma", color="#b8c9a3")

## Narratore delle didascalie e voce dei retroscena.
define n = Character(None, what_italic=False)
define rs = Character(None, what_color="#ff9fb0", what_italic=True)
