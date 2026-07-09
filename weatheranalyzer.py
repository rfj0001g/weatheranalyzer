import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

class WeatherAnalyzer:
    """
    A pipeline tool to process historical weather data as a single time series, 
    running time-series analyses and exporting results via Excel or Seaborn.
    """
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.df = None
        self.mom_df = None
        self.dod_df = None
        self.seasonal_dod_df = None
        
        # Mapping to translate month integers to full string names for chart titles
        self._month_names = {
            1: "January", 2: "February", 3: "March", 4: "April", 
            5: "May", 6: "June", 7: "July", 8: "August", 
            9: "September", 10: "October", 11: "November", 12: "December"
        }

    def load_and_prepare(self) -> pd.DataFrame:
        """Loads the CSV and prepares structural time features."""
        self.df = pd.read_csv(self.file_path)
        
        # Parse, sort, and re-index chronological timeline
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df = self.df.sort_values('date').reset_index(drop=True)
        
        # Engineer explicit time dimension fields
        self.df['year'] = self.df['date'].dt.year
        self.df['month'] = self.df['date'].dt.month
        self.df['decade'] = (self.df['year'] // 10) * 10
        return self.df

    def analyze_month_over_month(self) -> pd.DataFrame:
        """Calculates historical monthly metrics and MoM deltas across the timeline."""
        if self.df is None:
            raise ValueError("Data not loaded. Run load_and_prepare() first.")
            
        # Compile monthly aggregates globally across all data
        self.mom_df = self.df.groupby(['year', 'month']).agg(
            avg_min_temp=('min_temperature', 'mean'),
            avg_max_temp=('max_temperature', 'mean'),
            total_precip=('precipitation', 'sum')
        ).reset_index()
        
        # Compute absolute chronological shifts month-over-month
        self.mom_df['max_temp_mom_change'] = self.mom_df['avg_max_temp'].diff()
        self.mom_df['min_temp_mom_change'] = self.mom_df['avg_min_temp'].diff()
        return self.mom_df

    def analyze_decade_over_decade(self) -> pd.DataFrame:
        """Calculates multi-decade baseline climate shifts across the timeline."""
        if self.df is None:
            raise ValueError("Data not loaded. Run load_and_prepare() first.")
            
        # Compile 10-year macro aggregates globally
        self.dod_df = self.df.groupby(['decade']).agg(
            decade_avg_min=('min_temperature', 'mean'),
            decade_avg_max=('max_temperature', 'mean'),
            decade_total_precip=('precipitation', 'sum')
        ).reset_index()
        
        # Compute absolute decade-scale shifts
        self.dod_df['max_temp_dod_change'] = self.dod_df['decade_avg_max'].diff()
        self.dod_df['min_temp_dod_change'] = self.dod_df['decade_avg_min'].diff()
        return self.dod_df

    def analyze_seasonal_decade_over_decade(self) -> pd.DataFrame:
        """Compares identical calendar months across decades (e.g., Jan 1980 vs Jan 1990)."""
        if self.df is None:
            raise ValueError("Data not loaded. Run load_and_prepare() first.")
            
        # Isolate baseline blocks per month metric
        self.seasonal_dod_df = self.df.groupby(['decade', 'month']).agg(
            seasonal_avg_max=('max_temperature', 'mean'),
            seasonal_avg_min=('min_temperature', 'mean')
        ).reset_index()
        
        # Sort structurally to align matching target months across eras
        self.seasonal_dod_df = self.seasonal_dod_df.sort_values(['month', 'decade'])
        
        # Measure structural changes over time for matching months
        self.seasonal_dod_df['seasonal_max_change'] = self.seasonal_dod_df.groupby(['month'])['seasonal_avg_max'].diff()
        self.seasonal_dod_df['seasonal_min_change'] = self.seasonal_dod_df.groupby(['month'])['seasonal_avg_min'].diff()
        return self.seasonal_dod_df

    def run_all_analyses(self):
        """Executes the entire end-to-end data pipeline."""
        print("Initializing data preparation...")
        self.load_and_prepare()
        print("Calculating Month-over-Month targets...")
        self.analyze_month_over_month()
        print("Calculating Decade-over-Decade targets...")
        self.analyze_decade_over_decade()
        print("Calculating Seasonal Decade targets...")
        self.analyze_seasonal_decade_over_decade()
        print("All analytical calculations complete.")

    def export_to_excel(self, output_filename: str = "weather_analysis.xlsx"):
        """Saves all generated dataframes into a single multi-sheet Excel file."""
        if self.mom_df is None or self.dod_df is None:
            raise ValueError("No analysis found to export. Run run_all_analyses() first.")
        
        print(f"Exporting results to {output_filename}...")
        with pd.ExcelWriter(output_filename, engine='openpyxl') as writer:
            self.mom_df.to_excel(writer, sheet_name='Month_over_Month', index=False)
            self.dod_df.to_excel(writer, sheet_name='Decade_over_Decade', index=False)
            self.seasonal_dod_df.to_excel(writer, sheet_name='Seasonal_Decade', index=False)
        print("Excel export successful.")

    def plot_trends(self, target_month: int = 1, output_dir: str = "plots"):
        """Generates and saves Seaborn charts for chronological weather trends."""
        if self.mom_df is None or self.dod_df is None:
            raise ValueError("No analysis found to plot. Run run_all_analyses() first.")
        if not (1 <= target_month <= 12):
            raise ValueError("target_month must be an integer value between 1 and 12.")
            
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        sns.set_theme(style="whitegrid")
        
        # Plot 1: Overall Decade-over-Decade Average Max Temperature Evolution
        plt.figure(figsize=(10, 6))
        sns.lineplot(
            data=self.dod_df, 
            x='decade', 
            y='decade_avg_max', 
            marker='o', 
            linewidth=2.5,
            color='darkred'
        )
        plt.title('Decade-over-Decade Average Max Temperature Climate Shift')
        plt.xlabel('Decade Baseline Starting Year')
        plt.ylabel('Temperature Average')
        plt.tight_layout()
        plt.savefig(f"{output_dir}/overall_decade_trends.png", dpi=300)
        plt.close()

        # Plot 2: Seasonal Multi-Decade Changes for the SELECTED target month
        month_data = self.seasonal_dod_df[self.seasonal_dod_df['month'] == target_month]
        month_label = self._month_names.get(target_month, f"Month {target_month}")
        
        if not month_data.empty:
            plt.figure(figsize=(10, 6))
            sns.barplot(
                data=month_data, 
                x='decade', 
                y='seasonal_avg_max',
                color='teal'
            )
            plt.title(f'Historical Comparison of {month_label} Max Temperatures Across Decades')
            plt.xlabel('Decade')
            plt.ylabel(f'{month_label} Average Max Temperature')
            plt.tight_layout()
            
            file_friendly_name = month_label.lower()
            plt.savefig(f"{output_dir}/{file_friendly_name}_historical_comparison.png", dpi=300)
            plt.close()
            print(f"Seaborn trend plots ({file_friendly_name} evaluation included) saved to '{output_dir}/'.")
        else:
            print(f"Warning: No historical data records found for the month of {month_label} to plot.")
