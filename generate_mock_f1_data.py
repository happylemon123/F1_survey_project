import pandas as pd
import numpy as np
import random

# --- Configuration ---
NUM_RESPONDENTS = 5000
DRIVERS = [
    "Max Verstappen", "Lando Norris", "Oscar Piastri", 
    "Lewis Hamilton", "George Russell", "Charles Leclerc", 
    "Carlos Sainz", "Fernando Alonso", "Alex Albon"
]
TEAMS = [
    "Red Bull Racing", "McLaren", "Mercedes", "Ferrari", "Aston Martin", "Williams"
]

# Weights (to make it realistic, not just uniform random)
# Max/Red Bull are popular, Lando is rising.
DRIVER_WEIGHTS = [0.35, 0.20, 0.10, 0.15, 0.05, 0.10, 0.03, 0.01, 0.01]
TEAM_WEIGHTS = [0.30, 0.25, 0.15, 0.20, 0.05, 0.05]

def generate_rankings():
    """Generates a unique Top 3 ranking for a respondent."""
    # Pick 3 unique drivers based on weights
    # Note: np.random.choice with replace=False and weights is tricky, 
    # so we'll use a simpler approach for the mock:
    # Pick #1 based on weights, then remove from pool, pick #2, etc.
    
    rank1 = np.random.choice(DRIVERS, p=DRIVER_WEIGHTS)
    
    remaining_drivers = [d for d in DRIVERS if d != rank1]
    # Re-normalize weights for remaining
    remaining_weights = []
    for d in remaining_drivers:
        orig_idx = DRIVERS.index(d)
        remaining_weights.append(DRIVER_WEIGHTS[orig_idx])
    
    # Normalize to sum to 1
    total_w = sum(remaining_weights)
    norm_weights = [w/total_w for w in remaining_weights]
    
    rank2 = np.random.choice(remaining_drivers, p=norm_weights)
    
    remaining_drivers_2 = [d for d in remaining_drivers if d != rank2]
    # Simplified uniform choice for 3rd to save compute/logic complexity for mock
    rank3 = np.random.choice(remaining_drivers_2)
    
    return rank1, rank2, rank3

def main():
    print(f"Generating {NUM_RESPONDENTS} mock responses...")
    
    data = []
    for i in range(NUM_RESPONDENTS):
        # Demographics
        age = np.random.choice(["18-24", "25-34", "35-44", "45+"], p=[0.4, 0.3, 0.2, 0.1])
        location = np.random.choice(["Hong Kong", "UK", "USA", "Europe", "Other"], p=[0.6, 0.1, 0.1, 0.1, 0.1])
        
        # Favorites
        fav_team = np.random.choice(TEAMS, p=TEAM_WEIGHTS)
        
        # Rankings
        r1, r2, r3 = generate_rankings()
        
        # Psychographics (The "Fun" Data)
        vibe = np.random.choice(["🏎️🔥🇳🇱", "😴💤🛑", "🧡🚀🥝", "🔨🇬🇧☕"], p=[0.3, 0.1, 0.4, 0.2])
        spirit_animal = np.random.choice(["The Perfectionist", "The Jokester", "The Strategist"], p=[0.4, 0.4, 0.2])
        
        data.append({
            "respondent_id": f"resp_{i:05d}",
            "age_group": age,
            "location": location,
            "favorite_team": fav_team,
            "driver_rank_1": r1,
            "driver_rank_2": r2,
            "driver_rank_3": r3,
            "vibe_check": vibe,
            "spirit_animal": spirit_animal
        })
        
    df = pd.DataFrame(data)
    
    # Save
    filename = "f1_survey_mock_data.csv"
    df.to_csv(filename, index=False)
    print(f"Success! Saved to {filename}")
    print(df.head())

if __name__ == "__main__":
    main()
