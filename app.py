import streamlit as st
import pandas as pd

st.title("Student Management System")

if "students" not in st.session_state:
    st.session_state.students = []

st.header("Add Student")

name = st.text_input("Enter Student Name")
roll = st.text_input("Enter Roll Number")
course = st.text_input("Enter Course")

if st.button("Add Student"):
    if name and roll and course:
        st.session_state.students.append({
            "Name": name,
            "Roll Number": roll,
            "Course": course
        })
        st.success("Student Added Successfully")
    else:
        st.error("Please fill all fields")

st.header("Student Records")

if st.session_state.students:
    df = pd.DataFrame(st.session_state.students)
    st.table(df)
else:
    st.warning("No Student Records Found")

st.header("Delete Student")

delete_roll = st.text_input("Enter Roll Number to Delete")

if st.button("Delete Student"):
    original_length = len(st.session_state.students)

    st.session_state.students = [
        student for student in st.session_state.students
        if student["Roll Number"] != delete_roll
    ]

    if len(st.session_state.students) < original_length:
        st.success("Student Deleted Successfully")
    else:
        st.error("Student Not Found")