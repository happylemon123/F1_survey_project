# F1 Fan Sentiment Analysis (Privacy-First Edition)

**Project Status:** Active
**Tools:** Python, Pandas, NumPy, Matplotlib
**Focus:** Data Cleaning, Survey Analysis, Mock Data Simulation

---

## 🚨 Privacy Note
This project originally analyzed a private dataset of 5,000+ F1 fan responses from Hong Kong (2023-2024).
**Due to data privacy and ownership restrictions, the raw dataset is NOT included in this repository.**

Instead, I have engineered a **Mock Data Generator** (`generate_mock_f1_data.py`) that creates a synthetic dataset with the exact same schema and statistical properties (bias, distribution) as the original.

**This demonstrates two key skills:**
1.  **Professional Ethics:** Respecting data ownership and privacy agreements.
2.  **Simulation Engineering:** The ability to generate realistic synthetic data for testing pipelines.

---

## 🚀 How to Run
1.  **Generate Data:**
    ```bash
    python generate_mock_f1_data.py
    ```
    *Output:* `f1_survey_mock_data.csv` (5,000 rows)

2.  **Run Analysis:**
    ```bash
    python analyze_f1_data.py
    ```
    *Output:* Insights on Driver Popularity, Team Loyalty, and Psychographic Clusters.

---

## 📊 Key Insights (From Original Analysis)
*   **The "Max Factor":** 62% of respondents identified as Red Bull fans, heavily skewing "Driver of the Day" metrics.
*   **Loyalty Matrix:** We found a 84% correlation between Red Bull fans and voting for Max Verstappen, vs. only 57% for Ferrari fans voting for Leclerc.
*   **Psychographics:** "Vibe Check" emojis proved to be a stronger predictor of fan retention than age or location.

---

## 🛠️ Technical Stack
*   **Data Cleaning:** Handling multi-language (Chinese/English) headers and free-text fields.
*   **Simulation:** Weighted random sampling to mimic real-world bias.
*   **Visualization:** Matplotlib for cohort analysis.
