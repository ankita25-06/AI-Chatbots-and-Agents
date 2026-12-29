# Meeting Action Items

Extracts action items (owner, task, due date) from meeting notes. Runs offline, with no API key or AI model.

## Run (PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
Get-Content sample_input.txt | .\.venv\Scripts\python app.py
```

See `sample_input.txt` and `sample_output.json` for an example with made-up data.

## Test

```powershell
.\.venv\Scripts\python ..\..\scripts\run_agent_tests.py
```

## Limitations

Only finds one-line items such as `Name will/should/needs to/to task`, with a one-word name. Due dates must be a weekday, `tomorrow`, `next week` or `YYYY-MM-DD`.