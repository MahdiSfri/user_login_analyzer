# User Login Analyzer

A Python command-line tool that summarizes login events you enter. It reports the total number of logins, the number of unique users, and the login count per user. It also lists users who logged in exactly once and users who logged in more than three times. For users with more than three logins, it shows the time between consecutive logins in chronological order, even if the events were entered out of order.

## Run the analyzer

Requires **Python 3.10 or later**. No external packages are needed.

```bash
python3 user_login_analyzer.py
```

Enter one event per line in the format `username, YYYY-MM-DD HH:MM:SS`. If a line is invalid, the tool displays an error and lets you retry. Type `done` or submit a blank line to display the report.

## Example

Enter these lines at the prompts:

```text
ali, 2026-11-20 08:00:00
sara, 2026-11-20 08:30:00
ali, 2026-11-20 09:00:00
ali, 2026-11-20 10:30:00
ali, 2026-11-20 12:00:00
done
```

The report shows **5 logins** from **2 users**. `sara` logged in once, and `ali` logged in four times, with gaps of `1:00:00`, `1:30:00`, and `1:30:00`.

Events are kept in memory only. The tool does not read system login logs or save your input.
