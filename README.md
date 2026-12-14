# Factory Reallocation & Shipping Optimization Recommendation System

## Executive Summary
An end-to-end supply chain optimization and predictive analytics solution developed for **Nassau Candy Distributor**. By analyzing historical order fulfillment data across 48 US states, this system identifies geographic shipping inefficiencies, predicts order lead times, and recommends optimal factory reallocations to minimize transit distances and freight expenses.

---

## Key Business Impact

| Metric | Baseline (Current) | Optimized (Recommended) | Impact |
| :--- | :---: | :---: | :---: |
| **Total Orders Analyzed** | 10,194 | 10,194 | Full Network Coverage |
| **Average Shipping Distance** | 1,229.3 miles | 488.0 miles | **-60.3% Reduction** |
| **Estimated Freight Cost Savings** | — | **\$377,858.27** | High Cost Efficiency |

---

## Methodology & Technical Architecture
1. **Data Engineering & Geospatial Modeling:** Cleaned 10,194 order records and computed Haversine distances between 5 manufacturing plants and customer state centroids.
2. **Proximity-Based Optimization Engine:** Evaluated all candidate factories per order to determine minimum-distance fulfillment routes and quantified unit cost and lead time savings.
3. **Predictive Lead Time Modeling:** Trained a `RandomForestRegressor` (`scikit-learn`) utilizing distance, shipping mode, division, and regional features to forecast delivery timelines.
4. **Interactive Decision Dashboard:** Developed a `Streamlit` web application featuring cached data pipelines, dynamic regional filtering, and ranked product-level reallocation matrices.

---

## Repository Structure
```text
├── Nassau Candy Distributor.csv   # Raw historical order dataset
├── Candy.ipynb                    # End-to-end EDA, ML modeling & optimization notebook
├── optimized_nassau_candy.csv     # Processed dataset with optimal factory assignments
├── reallocation_matrix.csv        # Ranked product-region reallocation recommendations
├── app.py                         # Interactive Streamlit decision-support dashboard
└── README.md                      # Project documentation and executive summary
```

## How to Run Locally
```bash
pip install pandas numpy scikit-learn streamlit
streamlit run app.py
```
