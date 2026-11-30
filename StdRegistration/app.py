
import streamlit as st
import json, os

# OOP
class Student:
    def __init__(self, roll, name, attendance, marks):
        self.roll, self.name = roll, name
        self.attendance, self.marks = attendance, marks

    def average(self):
        return sum(self.marks) / 3

class MCAStudent(Student):
    pass

# File handling
FILE = "students.json"

def load():
    if os.path.exists(FILE):
        with open(FILE) as f:
            return json.load(f)
    return []

def save():
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

data = load()
st.title("MCA Student Management")

menu = st.sidebar.selectbox("Menu", ["Add", "View", "Search", "Delete"])

if menu == "Add":
    with st.form("add"):
        r = st.number_input("Roll No", 1, step=1)
        n = st.text_input("Name")
        a = st.number_input("Attendance %", 0.0, 100.0)
        m = [st.number_input(f"Subject {i}", 0, 100) for i in range(1, 4)]
        submit = st.form_submit_button("Add Student")

    if submit:
        try:
            if not n.strip() or any(s["roll"] == r for s in data):
                raise ValueError("Invalid name or duplicate roll number")
            if len(data) >= 30:
                raise ValueError("Maximum 30 students")
            obj = MCAStudent(r, n, a, m)
            data.append(vars(obj))
            save()
            st.success("Student Added!")
        except ValueError as e:
            st.error(str(e))

elif menu == "View":
    for s in data:
        obj = MCAStudent(**s)
        s["Average"] = round(obj.average(), 2)
    st.dataframe(data)

elif menu == "Search":
    r = st.number_input("Enter Roll No", 1, step=1)
    if st.button("Search"):
        result = next((s for s in data if s["roll"] == r), None)
        if result:
            st.write(result)
            st.write("Average:", round(sum(result["marks"]) / 3, 2))
        else:
            st.warning("Student not found")

elif menu == "Delete":
    r = st.number_input("Enter Roll No", 1, step=1)
    if st.button("Delete"):
        old = len(data)
        data[:] = [s for s in data if s["roll"] != r]
        save()
        st.success("Deleted!" if len(data) < old else "Not found")


