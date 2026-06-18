import streamlit as st
import pandas as pd
import numpy as np
import joblib

model = joblib.load('freight_cost_model.pkl')
columns = joblib.load('model_columns.pkl')

st.title('Freight Cost Predictor')
st.write('Predict shipment freight cost based on order details')

shipment_mode = st.selectbox('Shipment Mode', ['Air', 'Truck', 'Air Charter', 'Ocean'])
inco_term = st.selectbox('Vendor INCO Term', ['EXW', 'FCA', 'DDU', 'CIP', 'DDP', 'CIF', 'N/A - From RDC', 'DAP'])
fulfill_via = st.selectbox('Fulfill Via', ['Direct Drop', 'From RDC'])
product_group = st.selectbox('Product Group', ['HRDT', 'ARV', 'ACT', 'MRDT', 'ANTM'])
quantity = st.number_input('Line Item Quantity', min_value=1, value=1000)
line_value = st.number_input('Line Item Value (USD)', min_value=0.0, value=5000.0)
pack_price = st.number_input('Pack Price (USD)', min_value=0.0, value=10.0)
unit_price = st.number_input('Unit Price (USD)', min_value=0.0, value=1.0)
weight = st.number_input('Weight (Kilograms)', min_value=0.1, value=100.0)

if st.button('Predict Freight Cost'):
    input_dict = {col: 0 for col in columns}
    input_dict['Line Item Quantity'] = quantity
    input_dict['Line Item Value'] = line_value
    input_dict['Pack Price'] = pack_price
    input_dict['Unit Price'] = unit_price
    input_dict['Weight (Kilograms)'] = weight
    input_dict['value_per_kg'] = line_value / (weight + 1)
    input_dict['quantity_per_kg'] = quantity / (weight + 1)
    
    for col in [f'Shipment Mode_{shipment_mode}', f'Vendor INCO Term_{inco_term}',
                f'Fulfill Via_{fulfill_via}', f'Product Group_{product_group}']:
        if col in input_dict:
            input_dict[col] = 1

    input_df = pd.DataFrame([input_dict])
    prediction = model.predict(input_df)[0]
    st.success(f'Predicted Freight Cost: ${prediction:,.2f}')