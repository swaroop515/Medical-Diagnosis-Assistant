import streamlit as st
import pickle


from predictor import predict_disease
from recommendations import get_recommendation
from styles import load_css



st.set_page_config(
    page_title="Medical Diagnosis Assistant",
    page_icon="🩺",
    layout="wide"
)



st.markdown(
load_css(),
unsafe_allow_html=True
)



st.markdown(
"""
<h1>
🩺 Medical Diagnosis Assistant
</h1>
""",
unsafe_allow_html=True
)



st.write(
"AI based symptom analysis system"
)



symptoms = pickle.load(
open("models/symptoms.pkl","rb")
)



selected = st.multiselect(
"Select your symptoms",
symptoms
)



if st.button("🔍 Diagnose"):


    if len(selected)==0:

        st.warning(
        "Please select symptoms"
        )


    else:


        disease,confidence = predict_disease(selected)


        st.success(
        f"Possible Condition: {disease}"
        )


        col1,col2 = st.columns(2)


        with col1:

            st.metric(
            "Confidence",
            f"{confidence}%"
            )


        with col2:

            info = get_recommendation(disease)

            st.metric(
            "Doctor",
            info["doctor"]
            )



        st.subheader(
        "👨‍⚕️ Doctor Recommendation"
        )


        st.info(
        info["doctor"]
        )


        st.subheader(
        "Precautions"
        )


        for item in info["precautions"]:

            st.write(
            "✅",
            item
            )



st.warning(
"""
⚠️ This application is only for educational purposes.
Consult a qualified medical professional.
"""
)