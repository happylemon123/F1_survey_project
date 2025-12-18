import pandas as pd
import matplotlib.pyplot as plt
import os

# --- CONFIGURATION ---
# Use the Mock Data file by default for the public repo
FILE_MOCK = "f1_survey_mock_data.csv"

def load_data():
    if not os.path.exists(FILE_MOCK):
        print(f"Error: {FILE_MOCK} not found.")
        print("Please run 'python generate_mock_f1_data.py' first to generate the dataset.")
        return None
        
    print(f"Loading data from {FILE_MOCK}...")
    df = pd.read_csv(FILE_MOCK)
    return df

def analyze_driver_popularity(df):
    total_respondents = len(df)
    print(f"\n--- Driver Popularity (Top 3 Votes) ---")
    print(f"Total Respondents: {total_respondents}")
    
    # Melt the 3 rank columns into one list of drivers
    top_drivers = pd.concat([df['driver_rank_1'], df['driver_rank_2'], df['driver_rank_3']])
    counts = top_drivers.value_counts().head(5)
    
    print(f"{'Driver':<20} {'Votes':<10} {'% of Respondents'}")
    print("-" * 45)
    for driver, count in counts.items():
        # Percentage of respondents who included this driver in their Top 3
        unique_voters = df[
            (df['driver_rank_1'] == driver) | 
            (df['driver_rank_2'] == driver) | 
            (df['driver_rank_3'] == driver)
        ].shape[0]
        
        pct = (unique_voters / total_respondents) * 100
        print(f"{driver:<20} {unique_voters:<10} {pct:.1f}%")

def analyze_team_driver_correlation(df):
    print(f"\n--- Team vs. Driver Correlation (Machine Learning) ---")
    
    # 1. Create Contingency Table (Cross-Tabulation)
    crosstab = pd.crosstab(df['favorite_team'], df['driver_rank_1'])
    
    # 2. Normalize to get Probabilities (P(Driver | Team))
    prob_matrix = crosstab.div(crosstab.sum(axis=1), axis=0)
    
    # 3. Filter for significant relationships (> 10 votes)
    significant_teams = crosstab.sum(axis=1) > 10
    prob_matrix = prob_matrix[significant_teams]
    
    print(f"{'Team':<20} {'Most Correlated Driver':<25} {'Correlation (Confidence)'}")
    print("-" * 65)
    
    for team in prob_matrix.index:
        top_driver = prob_matrix.loc[team].idxmax()
        confidence = prob_matrix.loc[team, top_driver] * 100
        print(f"{team:<20} {top_driver:<25} {confidence:.1f}%")

def analyze_psychographics(df):
    print(f"\n--- Psychographic Analysis ---")
    print("Top 3 'Vibes':")
    print(df['vibe_check'].value_counts().head(3))
    
    print("\nTop 3 'Spirit Animals':")
    print(df['spirit_animal'].value_counts().head(3))

def main():
    df = load_data()
    if df is None: return

    analyze_driver_popularity(df)
    analyze_team_driver_correlation(df)
    analyze_psychographics(df)

if __name__ == "__main__":
    main()
