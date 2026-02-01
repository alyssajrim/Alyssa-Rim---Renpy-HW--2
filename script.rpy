# --- variables ---
default thumbelina_trust = 0
default mal_trust = 0

# --- characters ---
define t = Character("Thumbelina", color="#ffc0cb", image="thumbelina")
define m = Character("Mal", color="#7b00ff", image="mal")
define p = Character("Y/N", color="#ffffff")

# --- story ---
label start:
    scene bg ponyville with fade
    "The sun over Ponyville is almost blinding today. It's the kind of day that demands you be happy."

    show thumbelina regular at left with moveinleft
    t "There you are! I was starting to think a timberwolf got you... or worse, you decided to nap instead of hanging out with me!"
    
    p "Thumbelina’s wings are fluttering so fast they’re a blur. She’s leaning in a little closer than usual."

    show mal regular at right with moveinright
    m "Relax, Thumbelina. Some people actually value their personal space. Not that *you* would know anything about that."

    p "Mal rolls her eyes, but I catch her adjusting her mane. She's clearly acting like she doesn't care, but her wings are twitching."

"The two sisters are desperate to spend time with you. Who will you choose?"

menu:
        "Thumbelina, you look great today. Let's get cupcakes.":
            $ thumbelina_trust += 1
            jump path_sugar  
        "Mal, I think I need a break from the noise. Want to head to the forest?":
            $ mal_trust += 1
            jump path_forest

label path_sugar:
    scene bg sugarcube with wipeleft
    show thumbelina regular with dissolve
    
    t "I’m so glad you picked me! I mean... I’m glad you picked the cupcakes. But also me!"
    
    p "We sit inside Sugarcube Corner. It smells like vanilla and high expectations."
    
    show thumbelina sad with dissolve
    t "Um... [p]... I have to tell you something. Everyone expects me to be the \"bubbly\" one. It's like I'm performing a script I didn't write."
    
    t "When I’m with you... I feel like I can actually stop smiling for a second. Is that okay?"

    menu:
        "I like you better when you're being real.":
            $ thumbelina_trust += 2
            jump path_cliffhanger
        "Ponyville needs that smile, Thumbelina.":
            jump path_forest

label path_forest:
    scene bg forest with slideleft
    show mal regular with dissolve
    
    m "Finally. If I heard one more word from Thumbelina, I was going to lose my mind."
    
    p "We sit on a fallen log. Mal is staring at her hooves, but she’s sitting close enough that our wings touch."
    
    show mal mad with dissolve
    m "Don't get any ideas. I just didn't want to walk back alone. It's dangerous, or whatever."
    
    p "She looks away, but she's not moving away. That's a win in my book."
    
    m "Most ponies find me \"difficult\" because I don't fit the Ponyville mold. But you..."

    p "She pauses."

    show mal regular with dissolve
    m "You're actually tolerable."
    
    jump path_cliffhanger

label path_cliffhanger:
    scene black with fade
    
    "Everything feels still for a moment."
    
    if thumbelina_trust > mal_trust:
        scene bg sugarcube
        show thumbelina regular with dissolve
        t "[p]... there's something I've been meaning to ask you. Since the Summer Sun Celebration..."
        t "Would you... maybe... want to go to the Grand Galloping Gala with me?"
    else:
        scene bg forest
        show mal regular with dissolve
        m "Look, I’m only going to say this once, so don’t make me repeat it."
        m "I have an extra ticket to that stupid Gala. And I guess... it would be slightly less miserable if you were there."

    "The air is thick with tension. I open my mouth to answer, but then—"
    
    with hpunch # Shakes the screen for the cliffhanger effect
    window hide
    show text "{size=80}TO BE CONTINUED...{/size}" at truecenter
    with dissolve
    pause 3.0
    
    return