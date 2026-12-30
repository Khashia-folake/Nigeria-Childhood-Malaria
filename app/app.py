from pathlib import Path

import joblib
import pandas as pd
import streamlit as st

model_file = Path(__file__).parent.parent / "models" / "malaria_model.joblib"
bundle = joblib.load(model_file)

st.title("Childhood Malaria Risk (Nigeria)")
st.warning("This is not a diagnosis. A child who is unwell needs a test "
           "and a health worker, whatever this app says.")

values = dict(bundle["defaults"])

values["age_months"] = st.slider("Child's age (months)", 6, 59, 24)

labels = {
    "sex": "Child's sex",
    "state": "State",
    "urban_rural": "Urban or rural",
    "wealth": "Household wealth",
    "mother_education": "Mother's education",
    "electricity": "Electricity at home",
    "toilet_type": "Toilet type",
    "floor": "Floor material",
}

for name, label in labels.items():
    options = bundle["choices"][name]
    picked = st.selectbox(label, list(options))
    values[name] = options[picked]

if st.button("Check risk"):
    row = pd.DataFrame([values])[bundle["features"]]
    chance = bundle["model"].predict_proba(row)[0, 1]

    st.metric("Estimated chance of a positive test", f"{chance:.0%}")

    if chance >= bundle["cut"]:
        st.error("Higher risk: prioritise for testing, nets and health education.")
    else:
        st.success("Lower risk. This does not rule out malaria.")

    if values["urban_rural"] == bundle["choices"]["urban_rural"]["urban"]:
        st.info("For urban children the model missed most positive cases in testing.")

    st.caption("Facts not asked for are set to the most common value in the training data.")