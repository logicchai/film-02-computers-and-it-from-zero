# Exercises

Do them in this order. Look into `solutions/` only when you have written down what you think the reason is.

**1. As in the film.** Make a folder `shop`, in it `index.html` with title, heading, paragraph and a link to `contact.html`. Do not make `contact.html` yet: click the link first and read the code, then make the file and click again. Start your server inside `shop` and open the page.
Right when: the address begins with `localhost` (in the browser workplace: a `github.dev` address), and the Network tab shows 200 for `index.html` (or 304 if "Disable cache" is off).

**2. A little different.** Add `services.html`. In `index.html` write the link wrongly on purpose: `servises.html`. Click it, read the code, look at the line in the terminal. Then write the name in the link correctly, save and click again.
Right when: first 404, then 200, in the browser and in the terminal.

**3. Without help.** Three things in this folder do not work:
- `./start.sh` does not start
- `read_orders.py` works here, but not from the folder above. Try it: `cd ..`, then `python3 FOLDER/read_orders.py` with the name of this folder
- `bill.py` breaks when somebody writes 0 people. Wanted: a friendly sentence and the code 400 ("something is wrong with the request")

For each one write three lines into a new file `notes.txt`: the message, the reason, the cure. You do not know Python yet, so for the last two copy the changed lines from `solutions/` after you have written down the reason. Then go back into this folder (the one with `check_work.py` in it) and run `python3 check_work.py`.
Right when: `ALL RIGHT`.

**4. Your own.** The same two pages for a shop, clinic or school near you, only on your own computer. No private phone number, no names of people who did not agree.
Right when: both pages open each other.
