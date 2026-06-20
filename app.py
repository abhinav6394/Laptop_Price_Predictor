import streamlit as st
import pickle
import pandas as pd
import numpy as np
# Load the models
pipe = pickle.load(open('pipe.pkl', 'rb'))
df = pickle.load(open('df.pkl', 'rb'))

st.title("Laptop Price Predictor")

# Get user inputs
st.header("Enter Laptop Specifications")

company = st.selectbox('Brand',df['Company'].unique())
type = st.selectbox('Type',df['TypeName'].unique())
ram = st.selectbox('Ram (in GB)',[2,4,6,8,12,16,24,32,64])
weight = st.number_input("Weight of lappy (kg)", min_value=0.8, value=1.0, step=0.1, format="%.1f")
touchscreen = st.selectbox('Touchscreen', ['No','Yes'])
ips = st.selectbox('IPS', ['No','Yes'])
screensize = st.number_input('Screen Size (inches)', min_value=10.0, max_value=20.0, step=0.1)
resolution = st.selectbox('Resolution', ['1920x1080', '1366x768', '1600x900','3840x2160','3200x1800','2880x1800','2560x1600','2560x1440','2304x1440'])
cpu = st.selectbox('CPU', df['Cpu Brand'].unique())
hdd = st.selectbox('HDD (in GB)', [0, 256, 512, 1024])
ssd = st.selectbox('SSD (in GB)', [0, 128, 256, 512, 1024])
gpu = st.selectbox('GPU', df['Gpu_brand'].unique())
os = st.selectbox('Operating System', df['os'].unique())

# Predict button
if st.button("Predict Price"):
    # Convert inputs to correct format
    touchscreen_val = 1 if touchscreen == 'Yes' else 0
    ips_val = 1 if ips == 'Yes' else 0
    
    # Calculate PPI from resolution
    X_res = int(resolution.split('x')[0])
    Y_res = int(resolution.split('x')[1])
    ppi = ((X_res**2) + (Y_res**2))**0.5 / screensize
    
    # Create input dataframe with correct column names and order
    input_data = pd.DataFrame({
        'Company': [company],
        'TypeName': [type],
        'Ram': [ram],
        'Weight': [weight],
        'Touchscreen': [touchscreen_val],
        'Ips': [ips_val],
        'PPI': [ppi],
        'Cpu Brand': [cpu],
        'HDD': [hdd],
        'SSD': [ssd],
        'Gpu_brand': [gpu],
        'os': [os]
    })
    
    # Make prediction
    predicted_log_price = pipe.predict(input_data)[0]
    predicted_price = int(np.exp(predicted_log_price))
    
    st.success(f"The predicted price of this configuration is: ₹{predicted_price:,}")