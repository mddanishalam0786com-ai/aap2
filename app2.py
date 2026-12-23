import streamlit as st
st.title("Student Information System")

st.header("Enter Student Details")

name = st.text_input("Student Name")

age = st.number_input(
    "Enter Age",
    min_value=1,
    max_value=100
)

course = st.selectbox(
    "Select Course",
    ["BCA", "B.Tech", "MCA", "M.Tech"]
)

if st.button("Submit"):
    st.success("Student Details Submitted!")

    st.write("Name:", name)
    st.write("Age:", age)
    st.write("Course:", course)

