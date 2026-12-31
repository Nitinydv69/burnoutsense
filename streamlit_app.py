import os

import requests
import streamlit as st


def get_api_base_url() -> str:
    """Read the backend URL from Streamlit secrets or an environment variable."""
    try:
        configured = st.secrets.get("BURNOUTSENSE_API_URL")
    except Exception:
        configured = None

    return (
        configured
        or os.getenv("BURNOUTSENSE_API_URL")
        or "http://127.0.0.1:8000"
    ).rstrip("/")


API_URL = f"{get_api_base_url()}/predict"

st.set_page_config(
    page_title="BurnoutSense",
    page_icon="🧠",
    layout="centered",
)

st.title("🧠 BurnoutSense")
st.subheader("Student depression-risk research prototype")

st.warning(
    "Academic demonstration only. Do not enter real personal or sensitive "
    "information. This model is not a clinical assessment or diagnosis."
)

st.markdown(
    "Explore how academic, lifestyle and other survey indicators are passed "
    "to a machine-learning model. Predictions reflect the dataset label, "
    "**Depression**, rather than a clinically validated burnout measure."
)

with st.form("prediction_form"):
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.slider("Age", 15, 40, 23)
    city = st.selectbox("City", ["Mumbai", "Delhi", "Bangalore", "Chennai", "Pune"])
    profession = st.selectbox("Profession", ["Student"])
    academic_pressure = st.slider("Academic Pressure", 0, 10, 5)
    work_pressure = st.slider("Work Pressure", 0, 10, 2)
    cgpa = st.slider("CGPA", 0.0, 10.0, 6.4)
    study_satisfaction = st.slider("Study Satisfaction", 0, 10, 5)
    job_satisfaction = st.slider("Job Satisfaction", 0, 10, 4)
    sleep_duration = st.selectbox(
        "Sleep Duration",
        ["Less than 5 hours", "5-6 hours", "7-8 hours", "More than 8 hours"],
    )
    dietary_habits = st.selectbox(
        "Dietary Habits", ["Healthy", "Moderate", "Unhealthy"]
    )
    degree = st.selectbox("Degree", ["BCA", "B.Tech", "BSc", "MCA"])
    suicidal_thoughts = st.selectbox(
        "Have you ever had suicidal thoughts?", ["No", "Yes"]
    )
    work_study_hours = st.slider("Work / Study Hours", 0, 16, 6)
    financial_stress = st.slider("Financial Stress", 0, 10, 5)
    family_history = st.selectbox("Family History of Mental Illness", ["No", "Yes"])

    submitted = st.form_submit_button("Run research prediction", type="primary")

if submitted:
    payload = {
        "Gender": gender,
        "Age": age,
        "City": city,
        "Profession": profession,
        "Academic_Pressure": academic_pressure,
        "Work_Pressure": work_pressure,
        "CGPA": cgpa,
        "Study_Satisfaction": study_satisfaction,
        "Job_Satisfaction": job_satisfaction,
        "Sleep_Duration": sleep_duration,
        "Dietary_Habits": dietary_habits,
        "Degree": degree,
        "Have_you_ever_had_suicidal_thoughts": suicidal_thoughts,
        "Work_Study_Hours": work_study_hours,
        "Financial_Stress": financial_stress,
        "Family_History_of_Mental_Illness": family_history,
    }

    with st.spinner("Requesting a prediction..."):
        try:
            response = requests.post(API_URL, json=payload, timeout=30)
            response.raise_for_status()
            result = response.json()

            risk = result.get("mental_health_risk", "Unavailable")
            confidence = result.get("confidence")

            st.divider()
            st.info(
                f"Dataset-model output: **{risk}**"
                + (
                    f" · Model score: **{confidence}%**"
                    if confidence is not None
                    else ""
                )
            )
            st.caption(
                "The returned score is the model's maximum class probability; "
                "it has not been established as a calibrated clinical confidence."
            )

        except requests.exceptions.ConnectionError:
            st.error(
                "The prediction API could not be reached. Check the configured "
                "BURNOUTSENSE_API_URL and confirm the backend is running."
            )
        except requests.exceptions.Timeout:
            st.error("The prediction API timed out. Please try again later.")
        except requests.exceptions.HTTPError as exc:
            st.error(
                f"The prediction API returned HTTP {exc.response.status_code}. "
                "Check the backend logs before retrying."
            )
        except (ValueError, requests.exceptions.RequestException):
            st.error("The API response could not be processed. Please try again.")
