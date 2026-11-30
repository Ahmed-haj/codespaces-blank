
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Student Management", page_icon="🎓")

st.title("🎓 MCA Student Management System")

if "students" not in st.session_state:
    st.session_state.students = []

st.subheader("Add Student")

with st.form("student_form"):
    roll = st.number_input("Roll Number", min_value=1, step=1)
    name = st.text_input("Student Name")

    s1 = st.number_input("Subject 1 Marks", 0, 100)
    s2 = st.number_input("Subject 2 Marks", 0, 100)
    s3 = st.number_input("Subject 3 Marks", 0, 100)

    submit = st.form_submit_button("Add Student")

    if submit:
        if not name.strip():
            st.error("Enter student name")
        elif any(x["Roll No"] == roll for x in st.session_state.students):
            st.error("Roll number already exists")
        else:
            average = (s1 + s2 + s3) / 3

            st.session_state.students.append({
                "Roll No": roll,
                "Name": name,
                "Subject 1": s1,
                "Subject 2": s2,
                "Subject 3": s3,
                "Average": round(average, 2)
            })

            st.success("Student added successfully!")

st.divider()

st.subheader("Student Records")

if st.session_state.students:
    df = pd.DataFrame(st.session_state.students)
    st.dataframe(df, use_container_width=True)

    st.subheader("Search Student")

    search = st.number_input(
        "Enter Roll Number to search",
        min_value=1,
        step=1,
        key="search"
    )

    if st.button("Search"):
        result = df[df["Roll No"] == search]

        if not result.empty:
            st.write(result)
        else:
            st.warning("Student not found")

    st.subheader("Delete Student")

    delete_roll = st.number_input(
        "Enter Roll Number to delete",
        min_value=1,
        step=1,
        key="delete"
    )

    if st.button("Delete"):
        old_count = len(st.session_state.students)

        st.session_state.students = [
            x for x in st.session_state.students
            if x["Roll No"] != delete_roll
        ]

        if len(st.session_state.students) < old_count:
            st.success("Student deleted")
            st.rerun()
        else:
            st.warning("Student not found")

else:
    st.info("No student records available.")

