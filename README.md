# Amazon Retro Games Analytics

A Python dashboard for exploring retro gaming products in a CSV dataset. The project currently uses demonstration data and is not a live Amazon scraper.

## Features

- Generate demonstration product records in CSV format
- Remove duplicate or invalid records with a standard-library cleanup script
- Filter products by price
- View summary metrics, product details, and category information
- Explore prices and ratings with interactive Plotly charts
- Download the filtered CSV data
- Download a complete PDF analytics report

## Project Structure

```text
amazon-retro-games-scraper/
|-- scraper.py
|-- clean_data.py
|-- dashboard.py
|-- requirements.txt
|-- data/
|   `-- retro_games.csv
`-- venv/
```

- `scraper.py` creates demonstration records and writes `data/retro_games.csv`.
- `clean_data.py` removes duplicates and invalid price or rating values.
- `dashboard.py` runs the Streamlit dashboard.
- `requirements.txt` contains the dashboard dependencies.

## Data Notice

The included product records are fictional demonstration records. The project is labeled **DEMO - NOT LIVE AMAZON DATA** and does not collect live listings or prices from Amazon.

## Requirements

- Python 3.10 or newer
- Windows PowerShell

## Installation

From the project directory:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks virtual-environment activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## Usage

### 1. Generate the demonstration CSV

```powershell
python scraper.py
```

This creates `data/retro_games.csv`.

### 2. Clean the data

```powershell
python clean_data.py
```

The cleanup script removes duplicate product names and records with missing or invalid prices and ratings.

### 3. Start the dashboard

```powershell
python -m streamlit run dashboard.py
```

Open the local URL shown in the terminal, usually <http://localhost:8501>.

## Dashboard Output

The dashboard provides:

- Total products
- Average and highest price
- Average rating
- Price-range filtering
- Product information table
- Product price bar chart
- Price-versus-rating scatter chart
- Category distribution chart
- Five cheapest products
- CSV download
- PDF analytics report download

## Troubleshooting

### Module not found

Activate the virtual environment and install dependencies:

```powershell
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### CSV file not found

Run `python scraper.py` before starting the dashboard.

### Dashboard does not open

Ensure Streamlit is running and open the URL printed in the terminal.
