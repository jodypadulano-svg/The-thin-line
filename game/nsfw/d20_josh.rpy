## Scena intima del giorno 20: Sara e [nome_compagno] (brief docs/nsfw/brief/d20_josh.md).
## Scritta a mano (05/12), non con LM Studio: tools/nsfw/genera_scena.py la sovrascriverebbe.
## Chiamata da ep2_d20_camera, che ha già la porta, la lampada e la mano sul petto (punti 1-3)
## e il dopo con l'inchiostro sulla spalla (punto 6). Qui: spogliarsi, cercarsi, finire bene.
## Va bene per tutti e due; non «loud»; nessun altro uomo, nessuna umiliazione di Josh (F3).
## CG (Jody 05/12): E7a bottoni, E7b testiera, E7c insieme; il dopo è la E8 della scena chiamante.
## Ogni CG si collega solo quando il file esiste, così la dist non mostra segnaposti.

label nsfw_d20_josh:
    $ cg("Sara and Josh beside the bed in the lamplight, unbuttoning each other's shirts and laughing", "images/cg/ep2/d20_e7a_bottoni.webp")
    n "His shirt first. She does the buttons from the bottom up and he tries to help from the top down, and they meet in the middle and both stop, because it's ridiculous."
    s "We've done this before, you know."
    c "Not like this. You've got a system."
    s "I've got patience."
    n "Her own things come off in the wrong order, and something catches on an earring. He rescues it with enormous seriousness, as if it were a museum piece, and lays it on the chair on top of his badly ironed blue shirt."
    n "Then he just looks at her, in the lamplight she wouldn't let him turn off."
    c "Hello."
    sp "He hasn't looked at me like that in weeks. I'd forgotten how it feels. Like being the only lit window in the street."
    n "She unhooks her bra herself, slowly, because she wants to watch his face while she does it. It's worth it."

    n "They find each other the way people do who've had years of practice: no maps, no questions."
    n "He knows the place under her ear. She knows that he likes her hand flat on the small of his back, pulling him closer, as if he might otherwise wander off."
    n "He kisses her breasts as if he's been saving them up. She laughs, softly, and threads her fingers into his hair."
    sp "Warm. Everything's warm. The lamp, his mouth, the sheet."
    n "His hand slides between her thighs, slow and certain, and she opens for it without thinking."
    s "Mm. Yes. Don't stop doing that."
    c "I wasn't planning to."

    $ via_cg()
    $ cg("Josh on his knees on the bed rubbing his head after hitting the headboard, Sara in her underwear laughing with a hand over her mouth", "images/cg/ep2/d20_e7b_testiera.webp")
    n "Then he gets it wrong. He shifts to kiss her and his elbow lands squarely on her hair, and she yelps, and he jerks back and hits his head on the headboard."
    n "For a second they're both perfectly still. Then she's laughing so hard she has to put her hand over her mouth, because of the neighbours."
    c "Ow. Romance."
    s "Come here. Mind the hair. Mind your head. Mind everything."
    n "He's laughing too when she pulls him down on top of her, and still smiling when he slides inside her."
    sp "Oh. There you are."

    if fatto("ep1_d7_josh_precoce"):
        n "After a while he slows, goes very still, his forehead on her shoulder. She can feel him remembering that other night."
        s "Hey. Stay with me. We've got all night."
        n "He breathes out against her neck, long and shaky, and then he does. He stays."
        sp "There. That's it. That's us."
    else:
        n "He doesn't hurry. For once neither of them is thinking about the alarm, or the shields, or Monday."

    n "They move together slowly, an old easy rhythm, his weight on his forearms, her heels hooked behind his knees."
    n "The duvet slides off the end of the bed. Neither of them goes after it."
    $ via_cg()
    $ cg("Sara and Josh making love in the lamplight, the duvet on the floor; she holds his face in her hands and smiles up at him", "images/cg/ep2/d20_e7c_insieme.webp")
    s "Like that. Just like that."
    n "He listens. He's always been good at listening. She holds his face in both hands and watches him, and he watches her back."
    sp "I'm here. I'm all the way here. I don't want to be anywhere else."
    n "It builds in her quietly, without fireworks, like a room filling with light. When it comes she doesn't cry out. She just catches her breath and holds on to him, and smiles, and keeps smiling."
    n "He follows her a moment later, with a small surprised sound, her name half-said into her hair."
    n "Afterwards they stay as they are, forehead to forehead, getting their breath back, both of them grinning like idiots."
    c "Was that..."
    s "Yes. It really was."
    return
