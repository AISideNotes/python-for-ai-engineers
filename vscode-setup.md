# VS Code setup

Get VS Code from [code.visualstudio.com](https://code.visualstudio.com/).

## Extensions

| Extension | From | Used from |
|---|---|---|
| Python | Microsoft | Video 01. Python Debugger and Pylance come with it |
| Ruff | Astral | Video 02 |
| Jupyter | Microsoft | Video 02 |
| Material Icon Theme | Philipp Kief | Optional: nicer file icons |

## Settings

Press `Cmd+Shift+P` (`Ctrl+Shift+P` on Windows and Linux), choose **Preferences: Open User Settings (JSON)**, and add these inside the outer `{ }`:

```json
"[python]": {
  "editor.defaultFormatter": "charliermarsh.ruff",
  "editor.formatOnSave": true
},
"jupyter.interactiveWindow.textEditor.executeSelection": true
```

- The first part lets Ruff tidy your Python file every time you save.
- The last line makes `Shift+Enter` run the selected code in the interactive window. In the Settings page, search for **execute selection**.

## Shortcuts

On Windows and Linux, use `Ctrl` in place of `Cmd`.

| Keys | What it does |
|---|---|
| `Cmd+Shift+P` | Command Palette |
| `Cmd+,` | Settings |
| `Cmd+K`, then `Cmd+T` | Change the theme |
| `Cmd+=` | Zoom in |
| `Shift+Enter` | Run the selected code |
