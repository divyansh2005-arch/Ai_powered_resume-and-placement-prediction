import streamlit as st
import sys
import os

# allow imports from project folders
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from resume_parser.pdf_reader import extract_text_from_pdf
from resume_parser.skill_extractor import extract_skills
from resume_parser.feature_builder import build_features
from ml_model.predictor import predict
from recommendation_engine.recommender import generate_recommendations


# Page Title
st.title("AI Resume Analyzer")
st.write("Upload your resume and get placement prediction")


# Upload resume
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])


if uploaded_file is not None:

    st.write("Resume uploaded successfully")

    # STEP 1: Extract text from resume
    text = extract_text_from_pdf(uploaded_file)

    # STEP 2: Extract skills using BERT model
    skills = extract_skills(text)

    # STEP 3: Build ML features
    features = build_features(text, skills)

    # STEP 4: Predict placement
    prediction, probability = predict(features)

    # Convert probability to percentage
    prob_percent = round(probability * 100, 2)


    st.subheader("Placement Probability")
    st.write(f"{prob_percent}%")


    st.subheader("Placement Prediction")

    if prediction == 1:
        st.success("High chance of placement")
    else:
        st.error("Low chance of placement")


    # STEP 5: Generate recommendations
    recommendations = generate_recommendations(skills, text)

    st.subheader("Recommendations")

    if len(recommendations) == 0:
        st.success("Your resume looks strong!")
    else:
        for rec in recommendations:
            st.write("•", rec)