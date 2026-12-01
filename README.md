# Just Press It

Just press it, is a website game that I created out of curiosity and boredom, I saw the flag I knew I had to do something with that flag, it was almost like it was calling my name. So here we are, a button game where the only objective is to press a button, it was inspired by plug in, a really fun game and cookie clicker.

**Play it:** 

https://bigbutton-gilt.vercel.app/

## Why I made it

I like creating fun and quirky games and this really allowed me to embrance my inner child, the younger me would be really happy if he gets to play this game, it was inspired by plug in and cookie clicker.


## How it works

The page is created by Python. When you access it, the Flask application (app.py) executes the index() function. It compiles together all of the game information and then randomly re-arranges the distractors. The browser is then sent the completed web-page. This is why the game is coded in Python – altering a line within app.py and re-starting will alter what the game displays. 2. The browser accesses the chapters sequentially. Firstly, the JavaScript de-compresses the information and then loops through each chapter in turn.

Each chapter contains its own script. ‘await’ means to stop and wait for this to complete. Therefore the game stops and waits for the correct action to be performed. 3. ‘Await a click’ is fundamental. Typically, actions are performed thus:

say("Well done. Try again.");
await once( place( btn('Try again') ) );
btn() creates a button.
place() erases the screen and centres the button.
once() stops the game and waits for one click. It then increments the counter and proceeds with the story.
This basic structure is used for most actions. Sophisticated actions merely await alternative events. For example:

Don’t click: it simultaneously counts down a 15s timer and waits for a click. The script follows whichever of these occurs first and so determines which script line is shown.
Catch me: approximately 60 times per second, it assesses the proximity of the mouse to the button and moves it further away (but not faster than a maximum speed). A slow-moving mouse cannot get near enough, whereas a quick mouse movement is faster than this re-positioning and so successfully clicks the button.
Slider: Each frame the slider button is moved fractionally towards the mouse, although at a slower rate as it nears it. When you release the mouse, the button then retracts. This provides a sense of weight.
Lights out: An array of sixteen true/false variables. Clicking on a variable toggles it and also those surrounding it. The game ends when all 16 variables are true.
Multiply: Clicking on a button removes it and randomly generates between 2-6 fresh buttons. After every click, the script analyses 600 points on the screen to establish how many of these are occupied. Once 95% are occupied, it generates an additional ‘End this’ button above all others. Only this button can end the chapter.
Find the real button: All buttons vibrate. However, only the text ‘the real button’ embedded in the script line can end the chapter 


## What was hard / what I changed

To be fair nothing was really hard in this project I wanted to have some fun with buttons and I did so by this way, all I see is a win this was inspired by plug in

## Run it yourself

```bash
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000

**Testing shortcut:** add a chapter name to the address to jump straight to it, e.g. `http://127.0.0.1:5000/#finale`. The other names are `#flood`, `#lights`, `#eitherOr`, `#multiply`, `#findIt` and `#everything`.

## Hosting

Deployed on Vercel. `vercel.json` tells Vercel to run `app.py` as a Python function, so there's no build command or port to set.

## How I used AI

I used AI here to help me with buttons and in the 3rd level I had so many errors I used AI to assist me make this.(I also may have used a little bit of AI to create this readme)

## Made by

 Shesanth · [GitHub](https://github.com/myxghty)