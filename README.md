# Decoding Weather Patterns and Forecasting Extremes

AltSchool Africa 3rd Semester ML Capstone (2026 Data Science Baraka Cohort).
Author-
### EBERECHI BESSIE DONALDS

## Objective
Group 1,000 daily NOAA weather readings (205 stations, January to August 2025) into weather types, find unusual days, estimate temperature and detect rain.

## Setup and run
```bash
pip install -r requirements.txt
jupyter notebook notebooks/capstone_weather_ml.ipynb
```
Then choose **Run → Run All Cells**.

## Results on 41 unseen stations
| Temperature model | MAE (°F) | RMSE (°F) |
|---|---|---|
| Baseline (average) | 22.74 | 29.64 |
| **Ridge (chosen, tuned)** | **4.21** | **5.49** |
| Random Forest (tuned) | 4.37 | 5.60 |

| Rain model | Precision | Recall | F1 | ROC AUC | PR AUC |
|---|---|---|---|---|---|
| Baseline (never rain) | 0.000 | 0.000 | 0.000 | 0.500 | 0.084 |
| Logistic Regression (tuned) | 0.182 | 0.632 | 0.282 | 0.824 | 0.271 |
| **Random Forest (chosen, tuned)** | **0.342** | **0.684** | **0.456** | **0.883** | **0.450** |

Models were chosen by cross-validation, not by these test scores.

## Blog post
[Read it here](blog/blog_post.md). Published link: https://medium.com/@eberechidonalds/when-the-weather-turns-what-1-000-readings-can-tell-us-854481bc5980
