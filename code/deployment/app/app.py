# code/deployment/app/app.py
import streamlit as st
import requests

st.title("College Placement Prediction")

IQ = st.slider("IQ", 70, 150, 100)
Prev_Sem_Result = st.slider("Previous Semester Result", 0.0, 10.0, 6.0)
CGPA = st.slider("CGPA", 0.0, 10.0, 6.0)
Academic_Performance = st.slider("Academic Performance", 0, 10, 5)
Extra_Curricular_Score = st.slider("Extra Curricular Score", 0, 10, 5)
Communication_Skills = st.slider("Communication Skills", 0, 10, 5)
Projects_Completed = st.slider("Projects Completed", 0, 10, 0)
Internship_Experience = st.selectbox("Internship Experience", [0, 1])

if st.button("Predict"):
    payload = {
        "IQ": IQ,
        "Prev_Sem_Result": Prev_Sem_Result,
        "CGPA": CGPA,
        "Academic_Performance": Academic_Performance,
        "Extra_Curricular_Score": Extra_Curricular_Score,
        "Communication_Skills": Communication_Skills,
        "Projects_Completed": Projects_Completed,
        "Internship_Experience": Internship_Experience
    }
    
    response = requests.post("http://api:8000/predict", json=payload)
    
    if response.status_code == 200:
        result = response.json()
        st.write(f"Will you be placed in a company?: {'Yes' if result['placement']==1 else 'No'}")
    else:
        st.error("Error calling API")
