import streamlit as st
import pandas as pd
import sys

# Add src to path
sys.path.append("src")
from inference import predict_new_data

st.title("🛡️ Cybersecurity Threat Detection")

st.header("Input System Event Data")

# Simple input fields based on quick_test.ipynb
timestamp = st.number_input("Timestamp", value=126.233491)
process_id = st.number_input("Process ID", value=384)
parent_process_id = st.number_input("Parent Process ID", value=1)
user_id = st.number_input("User ID", value=1001)
process_name = st.text_input("Process Name", value="systemd-resolve")
event_id = st.number_input("Event ID", value=113)
event_name = st.text_input("Event Name", value="socket")
args_num = st.number_input("Arguments Number", value=2)
return_value = st.number_input("Return Value", value=15)

if st.button("Analyze Threat"):
    # Prepare data exactly like quick_test.ipynb
    test_data = {
        "timestamp": timestamp,
        "processId": process_id,
        "parentProcessId": parent_process_id,
        "userId": user_id,
        "processName": process_name,
        "eventId": event_id,
        "eventName": event_name,
        "argsNum": args_num,
        "returnValue": return_value,
    }
    
    try:
        df = pd.DataFrame([test_data])
        result = predict_new_data(df)
        
        anomaly = result["anomaly"].iloc[0]
        attack_type = result["attack_type"].iloc[0]
        
        if anomaly == 1:
            st.error("⚠️ ANOMALY DETECTED")
            st.error(f"🚨 ATTACK TYPE: {attack_type}")
        else:
            st.success("✅ NORMAL BEHAVIOR")
            
    except Exception as e:
        st.error(f"Error: {str(e)}")