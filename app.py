import streamlit as st 
import pandas as pd
import numpy as np
import plotly.express as px

from inference.predict_freight import predict_freight_cost
from inference.predict_invoice_flag import predict_invoice_flag

st.set_page_config(
    page_title= "Vendor Invoice Intelligence Portal",
    page_icon="$$",
    layout="wide"
)


st.markdown('''''')

st.divider()

st.sidebar.title("model selection")
selected_model = st.sidebar.radio(
    "choose prediction module",[
        "freight cost prediction ",
        "invoice manual approval flag"
    ]
)

st.sidebar.markdown('''
                    
**business impact**
-  improved invoice fraud & anomalies
- faster finance operations''')

if selected_model == "freight cost prediction ":
    st.subheader("freight cost predicton")
    st.markdown('''
                
                **objective:**
                predict freight cost for vendor''')
    
    with st.form("freight_form"):
        col1,col2 = st.columns(2)
        
        with col1:
            quantity = st.number_input(
                " quantity",
                min_value = 1,
                value=1200
            )
        
        with col2:
            dollars = st.number_input(
                " invoice dollars",
                min_value=1.0,
                value=18500.0
            )
        submit_freight = st.form_submit_button("predict freight cost")
    if submit_freight:
        input_data= {
                "quantity": [quantity],
                "dollars" : [dollars]
                
                
            }
        prediction = predict_freight_cost(input_data)["Predicted_freight"]
        
        st.success("prediction completed successfully.")
        st.metric(
            label = " estimated freight cost",
            value = f"${prediction[0]:,.2f}"
        )
        
        
else:
    st.subheader("invoice manual approval prdiction")
    
    st.markdown('''
                
                objective 
                ''')
    
    with st.form("invoice_flag_form"):
        col1,col2,col3 = st.columns(3)
        
        with col1:
            invoice_quntity = st.number_input(
                "invoice quantity",
                min_value=1,
                value=50,
                
            )
            freight = st.number_input(
                "freight cost",
                min_vlue = 0.0,
                value=1.73
            )
        
        with col2: 
            invoice_dollars = st.number_input(
                "invoice dollars",
                min_value=1.0,
                values=352.95
            )
            total_item_quantity= st.number_input(
                "total item quantity",
                min_value=1,
                value=162
                )
            
        with col3:
            total_item_dollars = st.number_input(
                "total item dollars",
                min_value=1.0,
                value=2476.0
                
            )
        submit_flag = st.form_submit_button("evaluate invoice risk")
    
    if submit_flag:
        input_data= {
            
            "invoice_quantity": [invoice_quntity],
            "invoice_dollars": [invoice_dollars],
            "freight": [freight],
            "total_item_quantity": [total_item_quantity],
            "total_item_dollars": [total_item_dollars]
        }
        
        flag_prediction = predict_invoice_flag(input_data)["Predicted_Flag"]
        
        is_flagged = bool(flag_prediction[0])
        
        
        if is_flagged:
            st.error("invoice requires **manual approval**")
        else:
            st.success("invoice is **safe for auto_approval**")
        
  