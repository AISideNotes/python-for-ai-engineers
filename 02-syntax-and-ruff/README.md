# 02 · Python Syntax, Clean Code and Interactive Mode

Read Python code, clean it with Ruff, and run it piece by piece.

**You need:** the `hello-python` project from [Video 01](../01-first-program/). To start from here instead, copy [that finished project](../01-first-program/hello-python/).

Open the `hello-python` folder in VS Code, and run every command from inside it.

## 1. Four spaces, two different programs

- [`steps/1_inside_else.py`](steps/1_inside_else.py): the last line is inside `else`
- [`steps/1_outside_else.py`](steps/1_outside_else.py): the same line, four spaces to the left

Put each one in `main.py`, run it, and just press Enter:

```bash
uv run main.py
```

One extra space gives an error instead: [`steps/2_one_extra_space.py`](steps/2_one_extra_space.py) (**broken on purpose**).

## 2. Read the messy function

Make a new file, `average.py`, and copy in [`steps/3_average_messy.py`](steps/3_average_messy.py) (**broken on purpose**). Can you find the mistake?

| In Python | In Java |
|---|---|
| `:` and 4 spaces | `{ }` |
| `#` | `//` |
| `and`, `or`, `not` | `&&`, `\|\|`, `!` |
| `None`, `True`, `False` | `null`, `true`, `false` |

## 3. PEP 8, Python's style guide

- 4 spaces for each level
- `average_rating`, not `averageRating`
- A space on each side of `=`
- Two blank lines around a function
- Imports at the top of the file

The full guide: [PEP 8](https://peps.python.org/pep-0008/)

## 4. Let Ruff clean it

```bash
uv add --dev ruff
uv run ruff format .
uv run ruff check .
uv run ruff check --fix .
```

- After `format`: [`steps/4_after_format.py`](steps/4_after_format.py)
- After `--fix`, and renaming the function to `average_rating`: [`steps/5_after_fix_and_rename.py`](steps/5_after_fix_and_rename.py)

To rename in VS Code, right-click the name and choose **Rename Symbol**.

To tidy the file every time you save, see [VS Code setup](../vscode-setup.md#settings).

## 5. Run it piece by piece

In the Python console:

```bash
uv run python
```

```python
>>> 2 + 3
5
>>> exit
```

In VS Code, add the Jupyter extension and this package:

```bash
uv add --dev ipykernel
```

Then turn on [the Shift+Enter setting](../vscode-setup.md#settings), select some code and press `Shift+Enter`. When it asks which Python to use, pick the one in `.venv`.

Run the function, then the `scores` line, then try these in the box at the bottom:

```python
sum(scores)  # 12
len(scores)  # 3
```

The last line gives a `NameError`: `rating` should be `ratings`. Fixed: [`steps/6_average_works.py`](steps/6_average_works.py)

## 6. It worked a second ago

[`steps/7_old_name_left_behind.py`](steps/7_old_name_left_behind.py) (**broken on purpose**) works in the interactive window, because the old `scores` is still in its memory. A normal run fails:

```bash
uv run average.py
```

After an edit like this, press **Restart** and run it all again.

Finished project: [`hello-python/`](hello-python/)

## Your task

Give AI this prompt:

```text
Write a ten-line Python function that finds the highest and lowest rating in a list. Don't explain it.
```

Run Ruff on the code, run it piece by piece, and explain each line to yourself. One example to compare with: [`solution/highest_and_lowest.py`](solution/highest_and_lowest.py)

## The question at the end

[`steps/8_forty_one.py`](steps/8_forty_one.py): type `4` and `1`. Why is the answer `41`? That's in Video 03.
