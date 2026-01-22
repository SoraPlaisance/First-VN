# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define t = Character("Tutorial-kun", color= "#d40000")

image tutorialkun1 = "tutorial-kun/1.png"
image tutorialkun2 = "tutorial-kun/2.png"
image tutorialkun3 = "tutorial-kun/3.png"
image tutorialkun4 = "tutorial-kun/4.png"
image tutorialkun5 = "tutorial-kun/5.png"
image tutorialkun6 = "tutorial-kun/6.png"
image tutorialkun7 = "tutorial-kun/7.png"
image tutorialkun8 = "tutorial-kun/8.png"
image tutorialkun9 = "tutorial-kun/9.png"
image tutorialkun10 = "tutorial-kun/10.png"

define c = Character("Tutorial-chan", color= "#00d4d4")

image tutorialchan1 = "tutorial-chan/1.png"
image tutorialchan2 = "tutorial-chan/2.png"
image tutorialchan3 = "tutorial-chan/3.png"
image tutorialchan4 = "tutorial-chan/4.png"
image tutorialchan5 = "tutorial-chan/5.png"
image tutorialchan6 = "tutorial-chan/6.png"
image tutorialchan7 = "tutorial-chan/7.png"
image tutorialchan8 = "tutorial-chan/8.png"
image tutorialchan9 = "tutorial-chan/9.png"
image tutorialchan10 = "tutorial-chan/10.png"
image tutorialchan11 = "tutorial-chan/11.png"

transform zoom_out:
    zoom 0.5

transform zoom_in:
    zoom 1.5

# The game starts here.

label start:
    $ player_name = renpy.input("What is your name?")
    $ player_name = player_name.strip() if player_name else "Player"

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene school_corridor_background at zoom_out

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show tutorialkun1 with dissolve

    # These display lines of dialogue.
    t "Hello [player_name]! Welcome to your first visual novel."
    hide tutorialkun1
    show tutorialkun4

    t "I'm so excited to be creating this with you!"
    hide tutorialkun4
    show tutorialkun6
    
    t "Are you having fun so far?"

    menu:
        "Yes, this is great!":
            hide tutorialkun6
            show tutorialkun4 with dissolve
            t "I'm glad you're enjoying it!"
            hide tutorialkun4
            show tutorialkun1
            t "Keep up the good work."
        "It's okay, I guess.":
            hide tutorialkun6
            show tutorialkun10 with dissolve
            t "I'm sorry to hear that."
            hide tutorialkun10
            show tutorialkun2
            t "You'll get the hang of it soon!"

label newCharacter:
    scene school_corridor_background at zoom_out
    hide tutorialkun2
    show tutorialchan1 with dissolve
    c "Hi [player_name], I'm Tutorial-chan!"

    hide tutorialchan1
    show tutorialchan11
    c "I'm here to help you too!"

    hide tutorialchan11
    show tutorialchan10
    c "Let's make a great visual novel together!"

    hide tutorialchan10
    show tutorialchan1 at left
    show tutorialkun1 at right with moveinright
    pause
    hide tutorialkun1
    show tutorialkun6 at right
    t "Now that you know how to add more than one character, why don't we try changing the scene?"
    hide tutorialkun6
    hide tutorialchan1

label changeScene:
    scene classroom at zoom_in with dissolve
    pause
    show tutorialkun4 with dissolve
    t "Great job! I knew you could do it."

    hide tutorialkun4
    show tutorialkun1 at left
    show tutorialchan1 at right with moveinright
    pause
    hide tutorialchan1
    show tutorialchan11 at right
    c "The more new things you try, the better you'll get!"

    hide tutorialchan11
    show tutorialchan1 at right
    hide tutorialkun1
    show tutorialkun6 at left
    t "Where should we go next, [player_name]?"

    # This ends the game.

    return
