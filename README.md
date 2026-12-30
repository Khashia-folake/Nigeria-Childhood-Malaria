# Nigeria Childhood Malaria Risk Prediction (Project 6)

Estimates which children aged 6 to 59 months are more likely to test positive for malaria, to help target nets, testing and health education. **It is not a diagnostic tool.**

## What is inside
- `notebooks/01_EDA.ipynb`: cleaning, charts, models and household clustering
- `app/app.py`: Streamlit demo
- `models/`: saved model
- `reports/`: charts

## Data
Nigeria Malaria Indicator Survey 2021, from The DHS Program (approval needed). The data is not included in this repository.

To rerun the analysis, request access, download the household member (PR) file in Stata format and put it in `data/raw/`.

## How to run
1. `pip install -r requirements.txt`
2. `streamlit run app/app.py`

## Method
10,655 children with a blood smear result, split by survey cluster. Compared a baseline, logistic regression, random forest, boosting and a neural network. Chosen model: tuned, calibrated random forest with a 0.20 cut-off.

## Results on the test set
| Recall | Precision | ROC-AUC | Brier |
|---|---|---|---|
| 0.75 | 0.32 | 0.70 | 0.160 |

## Limitations
- Urban recall was only 0.21, against 0.86 for rural children.
- About two in three warnings are false alarms.
- Factors are associations, not causes.
- Survey weights were not used.
- Data is from 2021 and may not reflect conditions today.