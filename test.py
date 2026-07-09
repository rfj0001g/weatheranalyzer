# Create an instance and pass your raw file
from weatheranalyzer import WeatherAnalyzer


analyzer = WeatherAnalyzer('weather_data.csv')

# Step 1: Run the math pipeline
analyzer.run_all_analyses()

# Step 2: Export a spreadsheet with 3 tabs
analyzer.export_to_excel('historical_climate_report.xlsx')

# 3. Evaluate and plot a chosen target month (e.g., 1 = January, 10 = October)
analyzer.plot_trends(target_month=10, output_dir='autumn_evaluations')

