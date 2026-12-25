# 01 · Python from Zero to Your First Program

Say hello, ask for a name, turn it green, and set up a real project with uv.

**You need:** [Python](https://www.python.org/downloads/) and [VS Code](https://code.visualstudio.com/) with the [Python extension](../vscode-setup.md).

On Windows, type `python` where you see `python3`.

## 1. Is Python here?

```bash
python3 --version
```

## 2. Hello, World!

Code: [`steps/1_hello.py`](steps/1_hello.py)

```bash
python3 hello.py
```

## 3. Make it talk to us

Code: [`steps/2_ask_name.py`](steps/2_ask_name.py), then with if and else: [`steps/3_if_else.py`](steps/3_if_else.py)

```bash
python3 main.py
```

The `f` before the quote makes it an f-string:

```python
print(f"Hello, {name}!")  # Hello, Alex!
print("Hello, {name}!")   # Hello, {name}!
```

## 4. Add colour, the manual way

Code: [`steps/4_green.py`](steps/4_green.py)

**Mac and Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install rich
python3 main.py
```

**Windows (PowerShell)**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install rich
python main.py
```

If PowerShell blocks the script, run this once, then activate again:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**`ModuleNotFoundError: No module named 'rich'` the next morning?** It's a new terminal, so activate again. You don't need to install again.

## 5. Install uv

**Mac and Linux**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell)**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then open a new terminal:

```bash
uv --version
```

More ways to install it: [uv docs](https://docs.astral.sh/uv/getting-started/installation/)

## 6. The same program on a newer Python

```bash
uv run --python 3.15 --with rich main.py
```

uv downloads Python 3.15 if you don't have it. Your own `python3` stays the same.

## 7. Start again, properly

```bash
uv init --no-package hello-python
cd hello-python
code .
```

Copy your code into the new `main.py`, then:

```bash
uv add rich
uv run main.py
```

Finished project: [`hello-python/`](hello-python/). To run it, download this repo, open that folder in a terminal and type `uv run main.py`.

## Your task

Ask for the city too, and print both on one line in a different colour. One answer: [`solution/name_and_city.py`](solution/name_and_city.py)

## The question at the end

[`steps/5_one_extra_space.py`](steps/5_one_extra_space.py) is **broken on purpose**. One extra space, and Python stops with an `IndentationError`. The answer is in [Video 02](../02-syntax-and-ruff/).
