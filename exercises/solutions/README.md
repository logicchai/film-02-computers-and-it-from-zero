# Solutions to exercise 3

| Message | Reason | Cure |
|---|---|---|
| `permission denied: ./start.sh` | the file has no x, nobody may run it (`ls -l` shows `-rw-r--r--`) | `chmod u+x start.sh`: only the owner gets the right. Not `chmod 777` |
| `FileNotFoundError: ... 'data/orders.csv'` | the path is counted from the folder where you stand, not from the script | at the top `from pathlib import Path`, then `open(Path(__file__).parent / "data" / "orders.csv", ...)` |
| browser: `500`, log: `ZeroDivisionError: division by zero` | nobody asked whether there is at least 1 person | ask before dividing and answer 400 with a friendly sentence, see `do_GET` in `bill.py` of the finished state |

The complete finished files are in the folder `finished`.
