import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------
# Title
# -------------------------
st.title("University Dashboard")

# -------------------------
# Load data
# -------------------------
df = pd.read_csv("university_student_data.csv")

# -------------------------
# Dataset preview
# -------------------------
st.subheader("Dataset Preview")
st.write(df.head())

# -------------------------
# Filters
# -------------------------
year_filter = st.selectbox("Select Year", sorted(df["Year"].unique()))
term_filter = st.selectbox("Select Term", df["Term"].unique())

filtered_df = df[(df["Year"] == year_filter) & (df["Term"] == term_filter)]

# -------------------------
# KPIs
# -------------------------
st.subheader("Key Metrics")

col1, col2 = st.columns(2)

col1.metric("Total Enrolled", int(filtered_df["Enrolled"].sum()))
col2.metric("Applications", int(filtered_df["Applications"].sum()))

# -------------------------
# Retention Rate Over Time (FIXED)
# -------------------------
st.subheader("Retention Rate Over Time")

retention = df[df["Term"] == term_filter].groupby("Year")["Retention Rate (%)"].mean()

fig, ax = plt.subplots()
retention.plot(marker='o', ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Retention Rate (%)")

st.pyplot(fig)

# -------------------------
# Student Satisfaction Over Time (FIXED)
# -------------------------
st.subheader("Student Satisfaction Over Time")

satisfaction = df[df["Term"] == term_filter].groupby("Year")["Student Satisfaction (%)"].mean()

fig, ax = plt.subplots()
satisfaction.plot(marker='o', ax=ax)
ax.set_xlabel("Year")
ax.set_ylabel("Satisfaction (%)")

st.pyplot(fig)

# -------------------------
# Enrollment by Department
# -------------------------
st.subheader("Enrollment by Department")

dept_data = filtered_df[
    [
        "Engineering Enrolled",
        "Business Enrolled",
        "Arts Enrolled",
        "Science Enrolled",
    ]
].sum()

fig, ax = plt.subplots()
dept_data.plot(kind="bar", ax=ax)
ax.set_ylabel("Number of Students")

st.pyplot(fig)