## Scena del giorno 38: il finale della storia per Joanie (brief docs/nsfw/brief/d38_joanie_racconto.md). Scritta da Claude (18/12).
## Solo parole: nessuna delle due tocca sé stessa o l'altra. È una fantasia, niente è successo. [nome_compagno] non si nomina.
## Quattro varianti secondo ep3_d38_joanie_fantasia: daniel, simon, ex (Jacob), scala. Sara ride e se la gode; Joanie ascolta dalla «poltrona».
## Parte dopo «Give her the ending.», sulla CG d38_j3c_racconta. Il codice riprende con «When she's finished there's a silence…».

label nsfw_d38_joanie_racconto:
    n "Sara doesn't hurry. She lets the film flicker for a moment first, because she can."
    sp "She asked for all of it. She's going to get all of it. Slowly."
    if fatto("ep3_d38_joanie_fantasia") == "daniel":
        s "He doesn't get up. He doesn't need to. He says, «Come here,» and I back up until I'm standing between his knees."
        s "He finds the zip. One tooth at a time. I can hear every single one of them, and so can you, in your armchair."
        s "The dress goes down round my ankles. He doesn't touch me. He just looks, for so long that I start laughing."
        s "Then his hands, both of them, on my hips. He pulls me down into his lap as if he'd decided where to put me weeks ago."
        $ cg("Joanie on the carpet by the light of the black-and-white film, flushed to the ears, both hands flat on the carpet, lips parted, listening as if she'd forgotten to breathe; Sara in fox pyjamas on her elbows, laughing softly as she talks", "images/cg/ep3/d38_j3e_poltrona.webp")
        n "Joanie makes a small sound in her throat. Sara grins at her, and doesn't stop."
        s "His mouth's on the back of my neck. His hand goes up under everything I've still got on, and he talks to me the whole time, very quietly, the way he talks about money."
        s "He tells me exactly what he's going to do. Then he does it. Exactly that, and nothing else, until I can't sit still in his lap."
        s "And every time I make a noise, I look at you. You don't look away once."
        sp "Look at her face. I'm doing that. With nothing but my mouth and one lamp."
    elif fatto("ep3_d38_joanie_fantasia") == "simon":
        s "So I count for him. Out loud. One, when he takes the bar out of my hands."
        s "Two, when he lifts me onto the bench as if I were part of the equipment. Three, when my top goes over my head and lands on the rowing machine."
        s "Four, he's on his knees in front of the bench. Five, his hands round my thighs, the way they go round my hips on the bar. All the way round."
        $ cg("Joanie on the carpet by the light of the black-and-white film, flushed to the ears, both hands flat on the carpet, lips parted, listening as if she'd forgotten to breathe; Sara in fox pyjamas on her elbows, laughing softly as she talks", "images/cg/ep3/d38_j3e_poltrona.webp")
        n "Joanie's mouth falls open. Sara holds up five fingers at her, very solemnly, and goes on."
        sp "She knows exactly what those hands feel like. I can see her knowing it. I like it more than I should."
        s "I lose count somewhere round six. It's something to do with his mouth. He's very patient. He says that's the whole point of training."
        s "And when I can't keep still any more, he looks up and says, «Three more.» And I laugh so hard the bench creaks."
        s "We do all three. On that bench, under the blue lights. Slow, and then not slow at all."
        s "And you're in the armchair by the mirrors. And in every one of the mirrors. There's nowhere I can look where you're not watching."
    elif fatto("ep3_d38_joanie_fantasia") == "ex":
        s "He needs both of them. One for my face, and one for the buttons. There's chalk on my cheek. He says sorry. I say I don't care, and I mean it more than anything I've said all year."
        s "He used to be hopeless with buttons. In the story he isn't. In the story he's had four years to practise."
        s "He lays me back on the felt. It's cold and green and there's a ball under my shoulder, and I'm laughing, and he kisses me so I'll stop."
        $ cg("Joanie on the carpet by the light of the black-and-white film, flushed to the ears, both hands flat on the carpet, lips parted, listening as if she'd forgotten to breathe; Sara in fox pyjamas on her elbows, laughing softly as she talks", "images/cg/ep3/d38_j3e_poltrona.webp")
        n "Joanie has stopped breathing. Sara notices, and drops her voice even lower, just to make her lean in."
        s "It's like a song I'd forgotten I knew all the words to. My body gets there before I do."
        s "Slow. So slow. As if he's got all night, and he's decided to use every minute of it on me."
        s "And when I'm about to come apart, I turn my head on the felt, and there you are in the armchair by the door, with your hand over your mouth."
        s "So I let you hear me. Both of you."
    else:
        s "He comes up the stairs to meet me. One step at a time, like the telegram, only the other way."
        s "He hasn't got a face. That's the best part. He's whoever I want, and tonight I want him to be nobody's."
        s "He stops one step below me, so we're the same height. He undoes my dress at the back without asking, because in films nobody asks, and it slides down the stairs after the telegram."
        s "And then he kneels. On the stairs. In black and white. I put one hand on the banister and hold on."
        $ cg("Joanie on the carpet by the light of the black-and-white film, flushed to the ears, both hands flat on the carpet, lips parted, listening as if she'd forgotten to breathe; Sara in fox pyjamas on her elbows, laughing softly as she talks", "images/cg/ep3/d38_j3e_poltrona.webp")
        n "Joanie gives a little gasp, as if the film had done it. Sara laughs, very softly, and goes on."
        s "The music swells. You know how it swells in those films. Every time it swells, so do I."
        s "He doesn't stop when the music stops. That's how I know it isn't the film any more."
        s "And you're in the armchair at the bottom of the stairs, where the audience ought to be. The only one in the whole cinema."
    n "Sara stops there. Not because it's finished. Because she's decided it is."
    s "The end."
    return
