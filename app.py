import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Student Study Planner", page_icon="📚")

st.title("📚 Smart Study Planner")
st.write("Plan your study schedule efficiently!")

# User Inputs
name = st.text_input("Enter your name:")
subjects = st.text_area("Enter subjects (comma separated):")
hours = st.number_input("How many hours can you study daily?", min_value=1, max_value=15)

if st.button("Generate Plan"):

    if subjects:
        subject_list = [s.strip() for s in subjects.split(",")]
        time_per_subject = round(hours / len(subject_list), 2)

        data = {
            "Subject": subject_list,
            "Hours per Day": [time_per_subject]*len(subject_list)
        }

        df = pd.DataFrame(data)

        st.success(f"Great {name}! Here's your daily plan:")
        st.table(df)

        quotes = [
            "Discipline beats motivation 🔥",
            "Consistency is power 💪",
            "Small steps daily = Big success 🚀",
            "Focus today, celebrate tomorrow 🎯"
        ]

        st.info(random.choice(quotes))

    else:
        st.warning("Please enter subjects!")