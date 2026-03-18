import pandas as pd
import plotly.express as px
import streamlit as st

from sample_data import build_publication_plan_rows, build_study_dataset, build_trial_message_map


st.set_page_config(page_title="Clinical Trial Communications Briefing", layout="wide")

st.title("Clinical Trial Communications Briefing")
st.caption("POC for publication-style scientific messaging and audience-specific medical communications planning.")

studies = build_study_dataset()
plan = build_publication_plan_rows(studies)
messages = build_trial_message_map(studies)

col1, col2, col3 = st.columns(3)
col1.metric("Studies", len(studies))
col2.metric("Therapy Areas", studies["therapy_area"].nunique())
col3.metric("Deliverable Types", plan["deliverable"].nunique())

st.subheader("Study Dataset")
st.dataframe(studies, use_container_width=True)

st.subheader("Message Framing")
for label, message in messages.items():
    st.markdown(f"**{label.title()}**: {message}")

st.subheader("Publication Plan")
st.dataframe(plan, use_container_width=True)

chart = px.bar(
    studies.groupby(["therapy_area", "outcome"]).size().reset_index(name="count"),
    x="therapy_area",
    y="count",
    color="outcome",
    barmode="group",
    title="Study Outcomes by Therapy Area",
)
st.plotly_chart(chart, use_container_width=True)

summary = pd.DataFrame(
    {
        "deliverable": plan["deliverable"].value_counts().index,
        "count": plan["deliverable"].value_counts().values,
    }
)
st.subheader("Deliverable Mix")
st.dataframe(summary, use_container_width=True)
