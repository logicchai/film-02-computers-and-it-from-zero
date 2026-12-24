# Film 2: Computers and IT from zero

A small web page, served from your own computer, and three files that are broken on purpose. Costs nothing.

| File | What it is |
|---|---|
| `start.sh` | two commands in a file, for file permissions |
| `read_orders.py` + `data/orders.csv` | adds up three orders |
| `bill.py` | a small server that splits a bill |
| `check_work.py` | looks at your work and says what is missing |

## Where you type
- **Browser workplace (the same for everybody):** Code, Codespaces, Create. The terminal is at the bottom. Stop it at github.com/codespaces when you have finished.
- **Mac:** open this folder in VS Code, then Terminal, New Terminal.
- **Windows:** the same, but write `py` instead of `python3`. `start.sh`, `ls -l` and `chmod` belong to Linux and Mac: do that part in the browser workplace.

## The commands of the film
```
pwd                                              where am I
ls -l                                            what is here, with the rights
mkdir shop                                       new folder
cd shop                                          go in        (cd .. goes back)
python3 -m http.server 8000 --bind 127.0.0.1     your server, started inside shop
```
Then open `http://localhost:8000`. In the browser workplace open the address in the tab **Ports** instead, and leave it Private. Ctrl+C stops the server, on the Mac too.

```
python3 bill.py                                  the bill, at http://localhost:8010
python3 read_orders.py                           three orders, total 3600
python3 check_work.py                            is everything right?
```
The page `shop/index.html` is written in the film; exercise 1 says what must be in it.

## If something is wrong
| You see | Look here |
|---|---|
| `Address already in use` | an old server is still running, stop it with Ctrl+C in its terminal, or take 8001 |
| on Windows no error, but the old page | two servers on one port are possible there: `netstat -ano` and stop the old one |
| 404 for `favicon.ico` | harmless, we made no small icon |
| 304 | the file did not change, the browser uses its copy |
| a list of files instead of your page | you started the server in the wrong folder, look with `pwd` |

These servers are for learning. Do not open them to the internet.
