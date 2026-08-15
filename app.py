import streamlit as st

st.title("🎓 Student Grade Calculator")

name = st.text_input("Enter Student Name")

maths = st.number_input("Enter Maths Marks", min_value=0.0, max_value=100.0)
python = st.number_input("Enter Python Marks", min_value=0.0, max_value=100.0)
english = st.number_input("Enter English Marks", min_value=0.0, max_value=100.0)

if st.button("Calculate Grade"):
    total = maths + python + english
    percentage = total / 3

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    st.subheader("===== RESULT =====")
    st.write("Student Name:", name)
    st.write("Total Marks:", total)
    st.write("Percentage:", round(percentage, 2))
    st.write("Grade:", grade)
        
        