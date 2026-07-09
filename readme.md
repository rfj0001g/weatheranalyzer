# Historical Weather Analytics Pipeline

A lightweight, high-efficiency Python data pipeline built using **Pandas**, **Seaborn**, and **OpenPyXL**. This project processes long-term historical weather data to analyze absolute Month-over-Month (MoM) and Decade-over-Decade (DoD) climate anomalies, treating the source logs as a unified continuous time-series.

NOTE: The weather data in this repo was generated using [meto API](https://open-meteo.com/en/docs/historical-weather-api). &nbsp; It contains historical weather data from 1940-2025 based on the following coordinates: 33.22N (-)97.09W
---

## 🚀 Features
* **Automated Data Preparation:** Chronologically sorts daily entries, parses calendar date blocks, and isolates decade baselines.
* **Month-over-Month Analytics:** Tracks micro-shifts in temperature averages and cumulative precipitation across consecutive months.
* **Decade-over-Decade Analytics:** Aggregates decades of metrics to calculate macro climate shifts.
* **Targeted Seasonal Deep-Dives:** Isolates and evaluates matching calendar months (e.g., comparing every January or July) across decades.
* **Multi-Format Export Engine:** Writes calculations directly into a multi-sheet Excel spreadsheet and renders high-resolution tracking graphics using Seaborn.

---

## 🛠️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd historical-weather-analytics
   ```

2. **Set up a virtual environment (Recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install dependencies:**
   Install all necessary analytical and plotting packages using the project `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```

---

## 📊 Expected CSV Data Format
The pipeline expects your source `csv` file to be formatted with a flat chronological structure. Columns can be in any layout, but must match these explicit headers:

| Column Name | Data Type | Description |
| :--- | :--- | :--- |
| `date` | YYYY-MM-DD | The chronological date of the tracking record |
| `min_temperature` | Float | The lowest recorded temperature for that day |
| `max_temperature` | Float | The highest recorded temperature for that day |
| `precipitation` | Float | Total liquid precipitation measurement |

---

## 💻 Quick Start Usage

Below is a complete execution script utilizing the core engine:

```python
from weather_analyzer import WeatherAnalyzer

# 1. Initialize the analyzer with your target CSV dataset
analyzer = WeatherAnalyzer('weather_data.csv')

# 2. Run the processing and calculation engine
analyzer.run_all_analyses()

# 3. Export data frames out into a single multi-sheet Excel report
analyzer.export_to_excel('consolidated_climate_report.xlsx')

# 4. Generate Seaborn trend graphics (Targeting Month 7 = July)
analyzer.plot_trends(target_month=7, output_dir='climate_visualizations')
```

---

## 📁 Repository Structure
```text
├── weather_analyzer.py      # Core WeatherAnalyzer pipeline class
├── main.py                  # Operational execution script
├── requirements.txt         # Project dependencies file
├── README.md                # Project documentation
├── weather_data.csv         # Your source weather data input
├── climate_report.xlsx      # Generated multi-tab data report (Output)
└── climate_visualizations/  # Generated Seaborn evaluation charts (Output)
    ├── overall_decade_trends.png
    └── july_historical_comparison.png
```
