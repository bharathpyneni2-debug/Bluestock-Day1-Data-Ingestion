# Bluestock Fintech Capstone — Day 1: Data Ingestion

## Project structure
- `data/raw/`: the 10 supplied CSV datasets and fetched NAV CSV files
- `data/processed/`: reserved for cleaned datasets
- `notebooks/`: analysis notebooks
- `sql/`: SQL scripts
- `dashboard/`: dashboard files
- `reports/`: generated data quality reports
- `data_ingestion.py`: dataset inspection and AMFI code validation
- `live_nav_fetch.py`: fetches NAV data from MFAPI
- `requirements.txt`: Python dependencies

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Run Day 1 scripts
```bash
python data_ingestion.py
python live_nav_fetch.py
```
`live_nav_fetch.py` requires an internet connection. It fetches the HDFC scheme code 125497 and the five codes listed in the assignment.

## GitHub
Create a new GitHub repository, then run these commands from this folder:
```bash
git init
git add .
git commit -m "Day 1: Data ingestion complete"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```
Replace the remote URL with your own GitHub repository URL.
