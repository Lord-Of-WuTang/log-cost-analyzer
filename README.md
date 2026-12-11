[README (1).md](https://github.com/user-attachments/files/36198648/README.1.md)
# Log & Cost Analyzer (`log-cost-analyzer`)

A command-line Python tool that parses application logs (`app.log`) and cloud billing records (`billing.csv`), displays formatted summaries in the terminal, and exports reports to `report.json` and `report.csv`.

## Features

- **Log Analysis:** Counts `ERROR` and `WARNING` events per service while safely skipping malformed log lines.
- **Cost & Budget Tracking:** Aggregates spending and budgets by team and flags teams over budget.
- **Formatted Output:** Renders clean CLI tables via `tabulate` and writes structured outputs (`report.json` and `report.csv`).

## Setup (Windows)

1. Navigate to the project folder and create a virtual environment:
   ```powershell
   cd log-cost-analyzer
   python -m venv .venv
   .venv\Scripts\activate
   ```
   *(If PowerShell blocks activation, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once.)*

2. Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

## Usage

```powershell
python main.py app.log billing.csv
```
