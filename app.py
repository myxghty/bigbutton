"""
Just Press It - a game made entirely of buttons.

Python (Flask) serves the site and holds all of the game's content:
the narrator's lines, the questions, and every button label.
The page reads that content and plays it out in the browser.

Run locally:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000
"""
import os
import random

from flask import Flask, jsonify, render_template

app = Flask(__name__)

AUTHOR = {"name": "Shesanth", "url": "https://github.com/myxghty"}

# ---------------------------------------------------------------------------
# Everything the narrator says, chapter by chapter
# ---------------------------------------------------------------------------
LINES = {
    # chapter 1: one button that keeps changing
    "start": "Press the button.",
    "again": "Nice. Again.",
    "smaller": "This one is a little smaller.",
    "bigger": "This one is a little bigger.",
    "catch": "Catch me.",
    "catch_sub": "It doesn't want to be pressed.",
    "catch_tired": "It's getting tired.",
    "catch_done": "Got it. Finally.",
    "hold": "Hold this one down.",
    "hold_sub": "Don't let go until it fills up.",
    "hold_short": "Longer than that.",
    "dont": "Do NOT press this button.",
    "dont_pressed": "You pressed it anyway. Bold.",
    "dont_resisted": "Wow, you have self control.",
    "flipped": "ǝɯ ssǝɹd",
    "flipped_sub": "Something is off.",
    "switch": "This button is a switch now.",
    "slider": "Slide to press.",
    "slider_sub": "It's a bit stiff.",
    "slider_back": "It slid back. Go all the way.",
    "five": "Press it five times.",
    "happening": "Hmm. Something is happening.",
    # chapter 2: the screen fills with buttons
    "flood": "Oh no. There are more of them.",
    "flood_sub": "Press every single one.",
    "flood_back": "Wait, some came back.",
    "flood_back_sub": "Of course they did.",
    "phew": "Phew.",
    # chapter 3: lights out
    "lights": "Light them all up.",
    "lights_sub": "Each press flips that button and the ones next to it.",
    "lights_skip": "this is too hard",
    "lights_gave_up": "Fine. The buttons forgive you.",
    "lights_done": "All lit. Look at you.",
    # chapter 5: multiply
    "multiply": "Press it.",
    "multiply_sub": "Just one more button. Promise.",
    "multiply_more": "That's not fewer buttons.",
    "multiply_full": "The screen is full of buttons.",
    "multiply_full_sub": "Find the one that ends this.",
    "end_this": "End this",
    # chapter 6: find the real one
    "find": "Only one of these is the real button.",
    "find_word": "the real button",          # these words in the line above are the actual button
    "find_sub": "Read carefully.",
    "find_done": "You found it.",
    # chapter 7: everything is a button
    "words": "Press every word.",
    "counter": "And the counter.",
    "counter_sub": "Yes, that one, at the bottom.",
    "narrator": "Even the narrator can be pressed. Go on, press this sentence.",
    "everything": "Okay. That's every button.",
    # finale
    "last": "This is the last button.",
    "the_end": "THE END",
    "or_is_it": "...or is it?",
    "there_is_more": "There is more??",
    "really_end": "That really was the end.",
    "thanks": "Thanks for pressing.",
    "again_button": "Press it all again",
}

FLOOD_LABELS = ["press", "me", "no, me", "hi", "pick me", "boop", "yes", "ok",
                "please", "hey", "here", "me!"]

WRONG_MESSAGES = ["That's a decoy.", "Nope.", "Not that one.", "Fake!",
                  "Close, but no.", "Read it again.", "So close."]

# chapter 4: this or that. (question, option A, option B, key to remember it by)
QUESTIONS = [
    ["Quick question.", "Cats", "Dogs", "pet"],
    ["Important question.", "Tea", "Coffee", "drink"],
    ["Which button?", "Left button", "Right button", "side"],
    ["Choose wisely.", "This one", "That one", "which"],
    ["Pick a colour.", "Red", "Also red", "red"],
    ["Final answer.", "Continue", "Continue", "go"],
]

# chapter 6: every one of these is a decoy - the real button is the words
# "the real button" in the narrator's sentence. "the correct button" is the sneakiest decoy.
CORRECT = "the correct button"
DECOYS = [
    "the correct buton", "the corrrect button", "tbe correct button", "the correct button.",
    "the correct buttons", "a correct button", "the correct one", "the right button",
    "correct button", "the incorrect button", "not the correct button", "the correct button?",
    "the corect button", "the correct bu tton", "the correct-button", "thee correct button",
    "the c0rrect button", "the correct butt0n", "the correct batton", "the correct button 2",
    "the collect button", "the connect button", "the correct mutton", "the correct bottom",
    "the correct baton", "the correctest button", "the coreect button", "tho correct button",
    "the correct buttom", "the correcr button", "the correct button!", "the corecct button",
]

# chapter 7: the first two words look like buttons, the rest look like plain text
WORDS_AS_BUTTONS = ["Now", "even"]
WORDS_AS_TEXT = ["the", "words", "are", "buttons"]


def content():
    """Everything the page needs, bundled up for the browser."""
    return {
        "author": AUTHOR,
        "lines": LINES,
        "flood": FLOOD_LABELS,
        "wrong": WRONG_MESSAGES,
        "questions": QUESTIONS,
        "correct": CORRECT,
        "decoys": random.sample(DECOYS, len(DECOYS)),   # shuffled fresh on every visit
        "words_buttons": WORDS_AS_BUTTONS,
        "words_text": WORDS_AS_TEXT,
    }


@app.route("/")
def index():
    return render_template("index.html", content=content())


@app.route("/api/content")
def api_content():
    """The same game content as JSON, handy for checking or reusing it."""
    return jsonify(content())


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)),
            debug=os.environ.get("FLASK_DEBUG") == "1")
