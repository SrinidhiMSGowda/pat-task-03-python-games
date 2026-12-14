# Task 3: Core Python games
Doc: https://docs.google.com/document/d/1J426F0lUYTxl63BjuUfRcoFxQgqxXpZihQpH9VKT1qA/edit

Use only variables, conditions, `for`/`while` loops and string handling.
1. **Guess the Number:** the program picks a random number in a range. The player keeps guessing, and each guess gets "too high", "too low" or "correct".
2. **Word Scramble:** shuffle a word from `['python', 'javascript', 'java', 'automation', 'pytest', 'guvi', 'selenium']`. The player keeps guessing the original word until they get it right.

Submit: GitHub repo with `main.py`.

## Run
```bash
python3 main.py
pip install pylint && pylint main.py
```

## Status
- Both games are implemented in `main.py` with a shared menu.
- Guess the Number handles non-numeric input and reports the attempt count.
- Word Scramble ignores case and spaces and keeps asking until the answer is right.
- `pylint main.py` gives **10.00/10**.

## Rules (from the task doc)
- [ ] All code in `main.py`, new GitHub repo, submit the repo URL
- [ ] Written by you - AI tools are forbidden (zero marks if detected)
- [ ] Proper comments, clean code
- [ ] `pylint main.py` passes cleanly
