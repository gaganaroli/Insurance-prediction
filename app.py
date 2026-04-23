import pickle
import numpy as np
import streamlit as st

# Load model
model = pickle.load(open('model.pkl', 'rb'))

# Title
st.title("Insurance Premium Price Prediction App")

# Inputs
age = st.number_input('Age', min_value=1, max_value=100, value=25)
gender = st.selectbox('Gender', ('male', 'female'))
bmi = st.number_input('BMI', min_value=10.0, max_value=50.0, value=30.0)
children = st.number_input('Children', min_value=0, max_value=10, value=0)
smoker = st.selectbox('Smoker', ('yes', 'no'))
region = st.selectbox('Region', ('southwest', 'southeast', 'northwest', 'northeast'))

# ========================
# Encoding (MATCH TRAINING)
# ========================

# gender → single column
gender = 0 if gender == 'male' else 1

# smoker
smoker = 1 if smoker == 'yes' else 0

# region → one-hot (drop_first=True used)
region_northwest = 1 if region == 'northwest' else 0
region_southeast = 1 if region == 'southeast' else 0
region_southwest = 1 if region == 'southwest' else 0

# Final input (ORDER MUST MATCH TRAINING)
input_data = np.array([[age, gender, bmi, children, smoker,
                        region_northwest, region_southeast, region_southwest]])

# ========================
# Prediction
# ========================
if st.button('Predict'):
    prediction = model.predict(input_data)
    st.success(f'Estimated Insurance Cost: ₹ {round(prediction[0], 2)}')