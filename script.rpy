# on_the_edge_week1.rpy
# Week 1 Ren'Py script for "On the Edge"
# Put this file into your Ren'Py game's 'game' folder.

define narrator = Character(None)
define sato = Character("Mr. Sato", color="#c8c8ff")
define rivera = Character("Ms. Rivera", color="#ffd0d0")
define mina = Character("Mina", color="#b2ffb2")
define kenji = Character("Kenji", color="#ffb2b2")
define principal = Character("Principal Tanaka", color="#f0e68c")

default grades = 3              # starting grade "points"
default teacher_trust = 0
default friendship_kenji = 0
default friendship_mina = 0
default expelled = False

# thresholds (tweak if you want)
define FAIL_THRESHOLD = 0       # grades <= this triggers expulsion
define WARNING_THRESHOLD = 2    # optional: when principal warns

init python:
    # helper to check if we should immediately expel the player.
    def check_expel():
        # This function will be called after major choices that affect grades/trust/behavior.
        if renpy.has_label("expulsion") and (grades <= FAIL_THRESHOLD or expelled):
            renpy.jump("expulsion")

# start label
label start:
    
    image none1 = im.Scale("images/none.jpg", 1980,1080)

    scene black
    show none1
   

    narrator "On the Edge — Week 1"
    narrator "You start the term on shaky ground. Every choice matters."
    jump day1

# Day 1
label day1:
    scene classroom_day
    with dissolve

    show mr sato

    sato "Your grades are on the edge. One more failure, and you're out. I don't want to expel you, but the rules are strict."
    menu:
        "How do you respond?"
        "I promise I'll do better.":
            $ teacher_trust += 1
            sato "...Good. I'll hold you to that."
        "Stay silent.":
            $ teacher_trust -= 1
            sato "Silence? That's not good enough."

    # After class scene: hallway with friends
    scene hallway_day
    with dissolve

    show kenji at  left
    show mina at right

    narrator "Kenji waves at you from the gate. Mina waits near the library doors."
    kenji "Yo! Forget homework, let's hit the arcade."
    mina "Don't listen to him. Let's study together. You need this."

    menu:
        "Choose where to go:"
        "Go with Kenji (Arcade)":
            $ friendship_kenji += 1
            $ grades -= 1
            narrator "You spend the afternoon playing games. It's fun — but your books stay untouched."
            $ check_expel()
        "Go with Mina (Library)":
            $ friendship_mina += 1
            $ grades += 1
            narrator "You and Mina quietly review notes. She smiles at your effort."
            $ check_expel()
        "Go home alone":
            narrator "You head home alone, feeling a little guilty but with time to yourself."
            $ check_expel()

    # Home
    scene bedroom_evening
    with dissolve
    narrator "Homework sits on your desk. It's waiting."
    menu:
        "At home, what do you do?"
        "Do the homework":
            $ grades += 1
            narrator "You finish your homework carefully. A small victory."
            $ check_expel()
        "Play video games":
            $ grades -= 1
            narrator "One more level turns into hours. Your homework remains incomplete."
            $ check_expel()
        "Sleep early":
            narrator "You decide to sleep early. Maybe tomorrow you'll be better prepared."
            $ check_expel()

    # End of day
    narrator "Day 1 ends."
    jump day2

# Day 2
label day2:
    scene classroom_day
    with dissolve

    show mrs rivera

    rivera "Pop quiz! Let's see who did their reading."

    # Quiz outcome depends on whether player studied: we check grades + prior homework choices
    # For simplicity: if grades >= 4 we treat as prepared, else not
    if grades >= 4:
        $ grades += 1
        narrator "Because you prepared, the quiz goes smoothly. You pass."
    else:
        $ grades -= 1
        $ teacher_trust -= 1
        narrator "You blank on several questions. The quiz doesn't go well."

    $ check_expel()

    # After class: courtyard
    image courtyard = im.Scale("images/courtyard_day.jpg", 1980,1080)
    scene courtyard
    with dissolve

    show kenji at right
    show mina at left 

    kenji "Man, quizzes are a joke. Let's skip tomorrow, no one will notice."
    mina "Don't even think about it. I'm making flashcards for the next lesson."

    menu:
        "What do you do?"
        "Join Kenji's plan":
            $ friendship_kenji += 1
            $ grades -= 1
            narrator "You agree to skip tomorrow. It feels rebellious, if risky."
            $ check_expel()
        "Study with Mina":
            $ friendship_mina += 1
            $ grades += 1
            narrator "Mina helps you make flashcards. You feel more confident."
            $ check_expel()
        "Refuse both":
            narrator "You politely refuse both offers and head home."
            $ check_expel()

    # Home choices
    scene bedroom_evening
    with dissolve
    menu:
        "At home:"
        "Review notes":
            $ grades += 1
            narrator "You review your notes — it's a quiet, productive evening."
            $ check_expel()
        "Watch TV":
            $ grades -= 1
            narrator "You watch a few shows and forget to study. The grade slips."
            $ check_expel()
        "Sleep":
            narrator "You sleep early and hope tomorrow is better."
            $ check_expel()

    narrator "Day 2 ends."
    jump day3

# Day 3
label day3:
    scene classroom_day
    with dissolve

    show mr sato

    sato "Homework check! Hand it in."

    # Check if homework was done recently — somewhat simplified: grades >= 4 means you likely did
    if grades >= 4:
        $ grades += 1
        $ teacher_trust += 1
        narrator "You hand in your homework. Mr. Sato nods approvingly."
    else:
        $ grades -= 1
        $ teacher_trust -= 1
        narrator "You didn't have your homework ready. Mr. Sato frowns."

    $ check_expel()

    # After class: stairs
    scene stairs_day
    with dissolve

    show kenji at right
    show mina at left

    kenji "Let's skip tomorrow. Just once."
    mina "Ignore him. I need a partner for the group project."

    menu:
        "What do you do?"
        "Skip with Kenji":
            $ friendship_kenji += 1
            $ grades -= 1
            narrator "You skip class with Kenji. Time is fun, but your record takes a hit."
            $ check_expel()
        "Join Mina's project":
            $ friendship_mina += 1
            $ grades += 1
            narrator "You accept Mina's offer to partner up. She seems relieved."
            $ check_expel()
        "Go home":
            narrator "You head straight home. Nothing else happens."
            $ check_expel()

    # Home choices
    scene bedroom_evening
    with dissolve
    menu:
        "At home:"
        "Do homework":
            $ grades += 1
            narrator "You complete your assignments and feel accomplished."
            $ check_expel()
        "Slack off":
            $ grades -= 1
            narrator "You waste the evening. The grade slips further."
            $ check_expel()
        "Sleep":
            narrator "You sleep, hoping the next day isn't worse."
            $ check_expel()

    narrator "Day 3 ends."
    jump day4

# Day 4
label day4:
    scene classroom_day
    with dissolve

    show mrs rivera

    rivera "Your essay assignment is due tomorrow. No excuses."

    # After class: library
    image library = im.Scale("images/library_day.jpg", 1980,1080)
    scene library
    with dissolve

    show mina at right
    show kenji at left

    mina "Let's brainstorm essay topics together."
    kenji "Forget essays. Nobody reads them anyway."

    menu:
        "Who do you spend time with?"
        "Study with Mina":
            $ friendship_mina += 1
            $ grades += 1
            narrator "You and Mina come up with a strong outline. You feel prepared."
            $ check_expel()
        "Hang with Kenji":
            $ friendship_kenji += 1
            $ grades -= 1
            narrator "You go with Kenji. You don't make much progress on the essay."
            $ check_expel()
        "Go home":
            narrator "You head home and decide what to do next."
            $ check_expel()

    # Home: start essay or not
    scene bedroom_evening
    with dissolve
    menu:
        "This evening:"
        "Start the essay":
            $ grades += 1
            narrator "You begin writing the essay, making steady progress."
            $ check_expel()
        "Ignore it":
            $ grades -= 1
            narrator "You put the essay off again. Time slips away."
            $ check_expel()
        "Sleep":
            narrator "You sleep, leaving it until morning."
            $ check_expel()

    narrator "Day 4 ends."
    jump day5

# Day 5
label day5:
    scene classroom_day
    with dissolve

    show mrs rivera at right

    rivera "Essays — hand them up."

    # Check for essay presence: if grades >= 4 likely written
    if grades >= 4:
        $ grades += 1
        $ teacher_trust += 1
        narrator "You hand in a well-written essay. Ms. Rivera smiles."
    else:
        $ grades -= 1
        $ teacher_trust -= 1
        narrator "You didn't hand in a solid essay. Ms. Rivera looks disappointed."
    $ check_expel()

    # After class: schoolyard; Kenji proposes prank
    scene schoolyard_day
    with dissolve

    show kenji at right

    kenji "Wanna prank the teacher? It'll be hilarious!"
    menu:
        "Do you join Kenji's prank?"
        "Yes, join Kenji":
            # Joining a prank is dangerous — immediate expulsion if caught.
            # We'll simulate a chance to get caught. If grades already low, treat as caught.
            $ friendship_kenji += 1
            if grades <= WARNING_THRESHOLD:
                # caught because you're on a bad streak – immediate expulsion
                narrator "The prank goes wrong, a teacher sees you and you're caught red-handed."
                $ expelled = True
                $ check_expel()
            else:
                narrator "You join the prank. For now, it seems to pass without a teacher noticing."
                $ check_expel()
        "No, refuse":
            $ friendship_kenji -= 1
            narrator "You refuse. Kenji scowls but walks away."
            $ check_expel()

    # Home
    scene bedroom_evening
    with dissolve
    menu:
        "At home:"
        "Do homework":
            $ grades += 1
            narrator "You make up for part of today by completing homework."
            $ check_expel()
        "Play games":
            $ grades -= 1
            narrator "You distract yourself with games. Tomorrow will be harder."
            $ check_expel()
        "Sleep":
            narrator "You go to sleep, hoping for a better day."
            $ check_expel()

    narrator "Day 5 ends."
    jump day6

# Day 6
label day6:
    scene classroom_day
    with dissolve
    narrator "Today's class will include group work. If you're partnered with Mina, she can carry you through."

    # After class: lockers — friends appear
    scene lockers_day
    with dissolve
    
    show kenji at right
    show mina at left

    kenji "Arcade's calling, man."
    mina "We should polish the essay before next week."

    menu:
        "Choose:"
        "Go with Kenji":
            $ friendship_kenji += 1
            $ grades -= 1
            narrator "You spend time in the arcade instead of schoolwork."
            $ check_expel()
        "Go with Mina":
            $ friendship_mina += 1
            $ grades += 1
            narrator "You and Mina refine the essay; it looks great."
            $ check_expel()
        "Go home alone":
            narrator "You walk home alone, thinking about your choices."
            $ check_expel()

    # Home
    scene bedroom_evening
    with dissolve
    menu:
        "This evening:"
        "Do homework":
            $ grades += 1
            narrator "You diligently work on assignments."
            $ check_expel()
        "Slack off":
            $ grades -= 1
            narrator "You waste the evening. The grade drops again."
            $ check_expel()
        "Sleep":
            narrator "You sleep, letting the day go."
            $ check_expel()

    narrator "Day 6 ends."
    jump day7

# Day 7
label day7:
    scene classroom_day
    with dissolve

    show mr sato at right

    sato "Weekly reports are back. Let's see how you're doing."

    if grades <= WARNING_THRESHOLD:
        narrator "Your grades are worrying. The principal wants to see you."
        jump principal_warning
    else:
        narrator "You're doing adequately. Teachers nod in acknowledgment."
        # After class an interaction
        scene hallway_day
        with dissolve

        show mina at right
        show kenji at left

        mina "I'm proud of you if you've kept up."
        kenji "Grades don't matter. Trust me."

        menu:
            "At home, what do you do tonight?"
            "Prepare for next week":
                $ grades += 1
                narrator "You prepare thoroughly for next week."
            "Waste time":
                $ grades -= 1
                narrator "You waste the evening and your grades slip."
            "Sleep":
                narrator "You sleep, hoping next week will be kinder."

        $ check_expel()
        narrator "Day 7 ends. Week 1 complete."
        # Return to a menu so you can choose to continue
        menu:
            "Continue to Week 2 (not included in this file)":
                jump week1_end

label principal_warning:
    image principal_office = im.Scale("images/principal_office.jpg", 1980,1080)
    scene principal_office
    
    with dissolve

    show principal at right

    principal "This is a warning. Another week like this and you will be expelled."
    $ teacher_trust -= 1
    narrator "The principal's words hang in the air. You feel the pressure."
    $ check_expel()
    narrator "Day 7 ends. Week 1 complete."
    menu:
        "Continue to Week 2 (not included in this file)":
            jump week1_end

label week1_end:
    scene black
    with fade
    narrator "END OF WEEK 1 (Ren'Py demo)."
    narrator "If you'd like, I can convert Week 2 next — or convert all 30 days into the same format."
    return

# Expulsion scene
label expulsion:
    scene principal_office with fade
    principal "I'm sorry. Given your record, the school has decided to expel you effective immediately."
    narrator "You feel the room tilt. The world narrows to a single moment of failure."
    # You can expand this with different reactions (Mina, Kenji, home life, etc.)
    menu:
        "Response:"
        "Accept it quietly":
            narrator "You gather your things and leave the office with a heavy heart."
        "Argue with the principal":
            narrator "You stand up and protest, but the decision holds. There's nothing more to do."
    narrator "GAME OVER — Expelled."
    # Return to main menu or allow restart
    return