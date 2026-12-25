# 🌦️ Decoding Weather Patterns and Forecasting Extremes

**An end-to-end supervised and unsupervised machine learning project on daily weather readings.**
AltSchool Africa, 3rd Semester Capstone (Data Science 2026 Baraka Cohort).

📖 **Read the story:** [Blog post on Medium] https://medium.com/@eberechidonalds/when-the-weather-turns-what-1-000-readings-can-tell-us-854481bc5980 · 📓 [Notebook](notebooks/capstone_weather_ml.ipynb)

## 🎯 Why it matters
Weather agencies and energy operators rely on daily sensor readings. This project asks:

1. Are there distinct types of weather day?
2. Which readings look unusual?
3. Can temperature be estimated from other measurements?
4. Can a rainy day be detected?

## 📊 The data
NOAA Global Surface Summary of the Day: **1,000 observations, 205 stations, January to August 2025** (`data/nooa.csv`).

**Source:** [NOAA National Centers for Environmental Information, Global Surface Summary of the Day](https://www.ncei.noaa.gov/access/search/data-search/global-summary-of-the-day). The 1,000-record sample was provided for the AltSchool Africa capstone.

| Group | Columns |
|---|---|
| Temperature and moisture (°F) | `temp`, `max`, `min`, `dewp` |
| Pressure (hPa) | `slp`, `stp` |
| Wind (knots) | `wdsp`, `mxpsd`, `gust` |
| Visibility (miles), rain and snow depth (inches) | `visib`, `prcp`, `sndp` |
| Weather flags (yes/no) | `fog`, `rain_drizzle`, `snow_ice_pellets`, `hail`, `thunder`, `tornado_funnel_cloud` |

**Data quirks handled**
- Codes such as 999.9 and 9999.9 mean “not measured” and were treated as missing.
- Many station pressure values had lost their leading “1000”.
- `gust` (90% missing) and `sndp` (81% missing) were not used.
- Rain is rare: only 80 of 1,000 records.

## 🛠️ Approach
- **Fair testing:** 20% of stations were held out, so no station appears in both training and testing.
- **No leakage:** gap filling and scaling are learned from training data only.
- **Unsupervised:** k-means (groups), PCA (two-dimensional map) and Isolation Forest (unusual days).
- **Supervised:** baseline, linear and Random Forest models, tuned with grouped cross-validation.

## 🔍 Findings

### 🗺️ Three types of weather day
Mild and calm, cold and still, and windy and chilly.

![Map of weather groups](reports/figures/05_weather_map.png)

The most unusual readings include a still day at −55 °F and a windy storm. They appear to be real extremes, but station records would be needed to confirm this.

### 🌡️ Temperature can be estimated well
| Model | MAE (°F) | RMSE (°F) |
|---|---|---|
| Baseline (average) | 22.74 | 29.64 |
| **Ridge (chosen, tuned)** | **4.21** | **5.49** |
| Random Forest (tuned) | 4.37 | 5.60 |

*MAE is the typical miss; RMSE gives big misses more weight. Lower is better.*

![Temperature errors](reports/figures/06_temperature_errors.png)

### 🌧️ Rain is much harder
| Model | Precision | Recall | F1 | ROC AUC | PR AUC |
|---|---|---|---|---|---|
| Baseline (never rain) | 0.000 | 0.000 | 0.000 | 0.500 | 0.084 |
| Logistic Regression (tuned) | 0.182 | 0.632 | 0.282 | 0.824 | 0.271 |
| **Random Forest (chosen, tuned)** | **0.342** | **0.684** | **0.456** | **0.883** | **0.450** |

The chosen model caught **13 of 19** rainy days, with **25** false alarms.

![Confusion matrix](reports/figures/07_confusion_matrix.png)

Adding PCA or cluster features gave no meaningful improvement.

## 🚀 Run it yourself
You need Python 3.12 or newer and Git.

```bash
git clone https://github.com/YOUR-USERNAME/3rd-semester-ml-capstone.git
cd 3rd-semester-ml-capstone
pip install -r requirements.txt
jupyter notebook notebooks/capstone_weather_ml.ipynb
```
Then choose **Kernel → Restart & Run All**.

## 📁 Project structure
```
data/              raw dataset
notebooks/         analysis and modelling
src/               reusable code: cleaning, clustering, modelling, charts
reports/figures/   exported charts
blog/              blog post in Markdown
LEARNING_NOTES.md  questions and answers about the choices made
```

## 🚧 Limitations
- Only eight months of data, with few readings per station.
- The rain test has just 19 rainy days, so its scores are uncertain.
- Many missing values had to be filled.
- Temperature is estimated from same-day readings. It is not a forecast.

## ⚠️ Disclaimer
This project is an academic study based on a sample of 1,000 NOAA observations from January to August, 2025. The findings demonstrate a complete machine learning workflow and offer a starting point for further work. Operational use would require more data and independent validation. NOAA has not reviewed or endorsed this analysis

## 👩🏽‍💻 Author
**Eberechi Bessie Donalds**, Data Science student at AltSchool Africa.
[GitHub](https://github.com/eberry001) · [Blog post] https://medium.com/@eberechidonalds/when-the-weather-turns-what-1-000-readings-can-tell-us-854481bc5980
