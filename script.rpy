
# THE HAUNTED HOUSE - CIS 1051 FINAL PROJECT

image bg exterior = im.Scale("images/House Exterior.jpg", 1280, 720)
image bg hallway = im.Scale("images/Python Game Hallway.jpg", 1280, 720)
image bg living = im.Scale("images/Python Game Living Room.jpg", 1280, 720)
image bg kitchen = im.Scale("images/Python Game Kitchen.jpg", 1280, 720)
image bg bedroom = im.Scale("images/Python Game Bedroom.jpg", 1280, 720)
image bg study = im.Scale("images/Python Game Study Room.png", 1280, 720)
image photo_object = im.Scale("images/Family photograph.jpg", 1280, 720)
image clock_object = im.Scale("images/clock.jpg", 1280, 720)
image drawer_object = im.Scale("images/Drawer.png", 1280, 720)
image jump_scare = im.Scale("images/Jump Scare.jpg", 1280, 720)
image door_object = im.Scale("images/door.jpg", 1280, 720)
image final_letter = im.Scale("images/letter.png", 1280, 720)

default clues = []
default chances = 3
default key_found = False
default drawer_open = False
default memory_solved = False
default photo_riddle_solved = False
default rosen_solved = False
default scare_seen = False
default photo_seen = False
default clock_seen = False
default name_seen = False
default living_intro = False
default kitchen_intro = False
default bedroom_intro = False
default study_intro = False
default hallway_intro = False
default hallway_trap_checked = False

screen room_menu(question, choices):
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        padding (30, 25)
        vbox:
            spacing 12
            text question size 28
            for choice in choices:
                textbutton choice action Return(choice)

screen inventory_screen():
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        padding (30, 25)
        vbox:
            spacing 10
            text "COLLECTED CLUES" size 28
            if clues:
                for item in clues:
                    text "- [item]"
            else:
                text "You have not found any clues yet."
            text "Remaining lives: [chances]"
            textbutton "Close" action Return()

screen objectives_screen():
    modal True
    frame:
        xalign 0.5
        yalign 0.5
        padding (30, 25)
        vbox:
            spacing 8
            text "INVESTIGATION OBJECTIVES" size 28
            text (("✓" if photo_seen else "-") + " Family photograph")
            text (("✓" if clock_seen else "-") + " Kitchen clock")
            text (("✓" if key_found else "-") + " Study key")
            text (("✓" if name_seen else "-") + " Bedroom clue")
            text (("✓" if drawer_open else "-") + " Open study drawer")
            text (("✓" if memory_solved else "-") + " Identity question")
            text (("✓" if photo_riddle_solved else "-") + " Photograph question")
            textbutton "Close" action Return()

label inventory:
    call screen inventory_screen
    jump hallway

label objectives:
    call screen objectives_screen
    jump hallway

label start:
    $ renpy.music.play("audio/Horror Music.mp3", fadein=2.0, loop=True)
    scene bg exterior with fade
    "You stand outside an old house."
    "You do not remember how you got here."
    "Something about this place feels familiar."
    "You have three lives. Wrong answers and dangerous decisions can cost you one."
    "If you lose all three, you will be trapped inside."
    pause 1.0
    $ renpy.sound.play("audio/Door Opening.mp3")
    scene bg hallway with fade
    "You step inside. The door closes behind you."
    "You hear a lock click."
    jump hallway

label hallway:
    scene bg hallway with fade
    if not hallway_intro:
        "You stand in a dark hallway."
        "Several rooms branch off from the entrance."
        "You feel like you have been here before."
        $ hallway_intro = True
    if not hallway_trap_checked:
        "A floorboard shifts beneath your foot."
        menu:
            "What do you do?"
            "Step over it":
                "You carefully avoid the loose board."
            "Press down on it":
                "The board suddenly gives way."
                $ chances -= 1
                "You lost one life."
                if chances <= 0:
                    jump trapped_ending
        $ hallway_trap_checked = True
    $ choices = []
    if not photo_seen:
        $ choices.append("Living Room")
    if not clock_seen:
        $ choices.append("Kitchen")
    if not (key_found and name_seen and scare_seen):
        $ choices.append("Bedroom")
    if not (drawer_open and memory_solved and photo_riddle_solved):
        $ choices.append("Study")
    $ choices.extend(["Objectives", "Collected Clues", "Front Door"])
    call screen room_menu("Where would you like to go?", choices)
    if _return == "Living Room":
        jump living_room
    elif _return == "Kitchen":
        jump kitchen
    elif _return == "Bedroom":
        jump bedroom
    elif _return == "Study":
        jump study_room
    elif _return == "Objectives":
        jump objectives
    elif _return == "Collected Clues":
        jump inventory
    elif _return == "Front Door":
        jump front_door

label living_room:
    scene bg living with fade
    if not living_intro:
        "Dust covers the furniture."
        "A family photograph sits on a small table."
        "The glass covering it is cracked."
        $ living_intro = True
    menu:
        "What would you like to do?"
        "Examine the photograph":
            if not photo_seen:
                scene photo_object with fade
                "You pick up the photograph."
                "The people in it seem strangely familiar."
                "On the back, someone has written:"
                "\"The last night we were all together.\""
                "\"I remember the time, even if I wish I didn't.\""
                $ photo_seen = True
                $ clues.append("Family photograph")
            else:
                "You have already examined the photograph."
            jump living_room
        "Return to the hallway":
            jump hallway

label kitchen:
    scene bg kitchen with fade
    if not kitchen_intro:
        "Everything is covered in dust."
        "Except for one thing: a clock hanging on the wall."
        $ kitchen_intro = True
    menu:
        "What would you like to do?"
        "Examine the clock":
            if not clock_seen:
                scene clock_object with fade
                "The clock has stopped at 10:10."
                "Its hands have not moved in years."
                "You feel an uneasy sense of recognition."
                $ clock_seen = True
                $ clues.append("Stopped clock")
            else:
                "You have already examined the clock."
            jump kitchen
        "Return to the hallway":
            jump hallway

label bedroom:
    scene bg bedroom with fade
    if not bedroom_intro:
        "The room is cold."
        "The curtains move, even though the window is closed."
        $ bedroom_intro = True
    if not scare_seen:
        "Something moves outside the window."
        scene jump_scare with vpunch
        $ renpy.sound.play("audio/Jump Scare.mp3")
        "A figure stands just beyond the glass."
        menu:
            "What do you do?"
            "Hide and wait":
                "You hide. After a moment, the figure disappears."
            "Look closer":
                "You move toward the window."
                "The figure suddenly rushes toward the glass."
                $ chances -= 1
                "You lost one life."
                if chances <= 0:
                    jump trapped_ending
        $ scare_seen = True
        scene bg bedroom with fade
        "The room is quiet again."
    menu:
        "What would you like to investigate?"
        "Look under the bed":
            if not key_found:
                "You reach beneath the bed and find a brass key."
                "A tag attached to it reads: STUDY."
                "It must belong to the locked drawer in the study."
                $ key_found = True
                $ clues.append("Brass key labeled STUDY")
            else:
                "You have already collected the key."
            jump bedroom
        "Examine the dresser":
            if not name_seen:
                "Inside the dresser, you find a small piece of paper."
                "Most of the writing has faded."
                "\"You were the one we tried to protect.\""
                $ name_seen = True
                $ clues.append("A damaged piece of paper")
            else:
                "You have already examined the dresser."
            jump bedroom
        "Return to the hallway":
            jump hallway

label study_room:
    scene bg study with fade
    if not study_intro:
        "The air feels colder in this room."
        "A desk sits beside the window."
        "A locked drawer is built into the desk."
        $ study_intro = True
    if not key_found:
        "The drawer has a keyhole, but it will not open."
        "You need to find the key beneath the bed in the bedroom."
        jump hallway
    if not drawer_open:
        scene drawer_object with fade
        "You take out the brass key."
        "It fits into the lock."
        "The drawer opens slightly, but something is still holding it shut."
        "A combination lock is attached to the front."
        "A message is scratched into the wood:"
        "\"Some moments are impossible to forget.\""
        "\"You have seen this number before.\""
        menu:
            "Enter the combination."
            "1010":
                "The lock clicks."
                $ renpy.sound.play("audio/Drawer Opening.mp3")
                "The drawer slowly opens."
                $ drawer_open = True
                $ clues.append("Opened the study drawer")
            "1147":
                "The lock does not move."
                $ chances -= 1
                "You lost one life."
                if chances <= 0:
                    jump trapped_ending
                jump study_room
            "1001":
                "The lock does not move."
                $ chances -= 1
                "You lost one life."
                if chances <= 0:
                    jump trapped_ending
                jump study_room
    jump drawer_puzzles

label drawer_puzzles:
    scene drawer_object with fade
    "Inside the drawer is a handwritten page."
    "The handwriting looks familiar."
    $ choices = []
    if not memory_solved:
        $ choices.append("Read the identity riddle")
    if not photo_riddle_solved:
        $ choices.append("Read the photograph question")
    if not rosen_solved:
        $ choices.append("Look at the other writing")
    $ choices.append("Return to the Study")
    call screen room_menu("What would you like to examine?", choices)
    if _return == "Read the identity riddle":
        jump identity_riddle
    elif _return == "Read the photograph question":
        jump photograph_riddle
    elif _return == "Look at the other writing":
        jump rosen_question
    elif _return == "Return to the Study":
        jump hallway

label identity_riddle:
    scene drawer_object
    "A few lines have been written across the page."
    "\"I belonged to this house before I ever left it.\""
    "\"I remember a night that everyone else forgot.\""
    "\"I survived, but I never truly escaped.\""
    "Who was the only person who made it out alive?"
    menu:
        "Choose your answer."
        "The mother":
            "That does not seem right."
            $ chances -= 1
        "The father":
            "That does not seem right."
            $ chances -= 1
        "The youngest child":
            "The words on the page suddenly make sense."
            "A memory begins to return."
            "You remember being led away from the house that night."
            $ memory_solved = True
            $ clues.append("Remembered your identity")
        "The older brother":
            "That does not seem right."
            $ chances -= 1
    if chances <= 0:
        jump trapped_ending
    jump drawer_puzzles

label photograph_riddle:
    scene drawer_object
    "What did the writing on the photograph call that evening?"
    menu:
        "Choose your answer."
        "The first night we were alone":
            "That is not what the photograph said."
            $ chances -= 1
        "The last night we were all together":
            "You remember the words written on the back."
            "The memory becomes clearer."
            $ photo_riddle_solved = True
            $ clues.append("Remembered the photograph")
        "The night we moved away":
            "That does not sound familiar."
            $ chances -= 1
    if chances <= 0:
        jump trapped_ending
    jump drawer_puzzles

label rosen_question:
    scene drawer_object
    "You find some writing beneath the page."
    "\"You were not supposed to find your way here alone.\""
    "\"Someone made sure you returned.\""
    "Who arranged for you to come back to this house?"
    menu:
        "Choose your answer."
        "Ada Lovelace":
            "That does not seem right."
            $ chances -= 1
        "Andrew Rosen":
            "(ps. hoping for at least a c+ on this please ;) - H.A.)"
            $ rosen_solved = True
            $ clues.append("A mysterious message")
        "Alan Turing":
            "That does not seem right."
            $ chances -= 1
    if chances <= 0:
        jump trapped_ending
    jump drawer_puzzles

label front_door:
    scene door_object with fade
    "You approach the front entrance."
    if not key_found:
        "The door is locked. You need a key."
        jump hallway
    "You take the brass key and unlock the door."
    "Click. The door slowly opens."
    menu:
        "What do you do?"
        "Leave the house":
            if photo_seen and clock_seen and name_seen and drawer_open and memory_solved and photo_riddle_solved:
                jump truth_ending
            else:
                jump escape_ending
        "Stay inside":
            "You hesitate. Something tells you not to leave."
            jump trapped_ending

label truth_ending:
    scene bg exterior with fade
    "You step outside and onto the porch."
    "Something catches your eye beside the front door."
    "An old envelope rests on the porch."
    "Your name is written across the front."
    "You pick it up and open it."
    window hide
    scene final_letter with fade
    pause
    window show
    "You look back at the house."
    "For the first time, it no longer feels unfamiliar."
    centered "YOU WIN!"
    return

label escape_ending:
    scene bg exterior with fade
    "You step outside and leave the house behind."
    "You are finally free."
    "But as you walk away, you realize there are still things you do not understand."
    "You escaped, but the truth remains hidden."
    centered "YOU ESCAPED, BUT DID NOT SOLVE THE MYSTERY."
    return

label trapped_ending:
    scene bg hallway with fade
    "The hallway suddenly grows darker."
    "You hear the doors closing around you."
    "You try to run, but your legs will not move."
    "A whisper comes from somewhere behind you."
    "\"Welcome home.\""
    scene bg exterior with fade
    centered "GAME OVER"
    return