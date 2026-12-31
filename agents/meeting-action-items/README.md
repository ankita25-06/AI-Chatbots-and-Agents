# Meeting Action Items

Extracts action items (owner, task, due date) from meeting notes. It uses pattern matching, so it runs offline with no API key or AI model.

## Run (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
Get-Content sample_input.txt | .\.venv\Scripts\python app.py
```

## Output

- `action_items`: lines that match the pattern.
- `needs_review`: lines that may be tasks but don't match. Please check these yourself.

See `sample_input.txt` and `sample_output.json` for an example with made-up data.

## Test

```powershell
.\.venv\Scripts\python ..\..\scripts\run_agent_tests.py
```

## Limitations

- Action items must be one line, like `Name will/should/needs to/to task`, with a one-word capitalised name.
- Due dates must be a weekday, `tomorrow`, `next week` or `YYYY-MM-DD`.
- Lines without cue words such as `will`, `should` or `please` can be missed completely.
- A word such as `Monday` at the start of a sentence can be mistaken for a name.