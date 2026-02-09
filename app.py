import streamlit as st
import pandas as pd
import pickle

# 1. LOAD THE TRAINED MODEL
with open('bandgap_model.pkl', 'rb') as f:
    model = pickle.load(f)

# 2. TITLE AND DESCRIPTION
st.title("🧪 Material Band Gap Predictor")
st.write("""
**Project by Aditya Raunak**
This AI tool predicts the electronic Band Gap of a 2D material based on its 
Formation Energy and Exfoliation Energy.
""")

# 3. SIDEBAR INPUTS
st.sidebar.header("Input Parameters")

# Sliders for the user to change values
formation_energy = st.sidebar.slider(
    "Formation Energy (eV/atom)", 
    min_value=-2.0, 
    max_value=2.0, 
    value=-0.5
)

exfoliation_energy = st.sidebar.slider(
    "Exfoliation Energy (meV/atom)", 
    min_value=0.0, 
    max_value=200.0, 
    value=60.0
)

# 4. PREDICTION BUTTON
if st.button("Predict Band Gap"):
    # Create a small dataframe for the model input
    input_data = pd.DataFrame({
        'Formation Energy (eV)': [formation_energy],
        'Exfoliation Energy (meV/atom)': [exfoliation_energy]
    })
    
    # Predict
    prediction = model.predict(input_data)[0]
    
    # Display Result
    st.subheader(f"Predicted Band Gap: {prediction:.3f} eV")
    
    # Add some "Intelligence" (Interpretation)
    if prediction < 0.1:
        st.info("Class: Likely Metallic ⚡")
    elif prediction > 2.0:
        st.warning("Class: Likely Insulator 🧱")
    else:
        st.success("Class: Semiconductor 🔋")