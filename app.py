import streamlit as st

st.title("Student Record")
st.write("This is a simple student record application.")
name = st.text_input("Enter Student Name:")
age = st.number_input("Enter Student Age:")
marks = st.number_input("Enter Student Marks:")
grade = st.selectbox("Select Student Grade:", ["A", "B", "C", "D", "F"])

if marks >=90:
    print("Grade A")
elif marks >=80:
    print("Grade B")
elif marks >=70:
    print("Grade C")
elif marks >=60:
    print("Grade D")
else:
    print("Grade F")

if st.button("Submit"):
    st.write("Student Name:", name)
    st.write("Student Age:", age)
    st.write("Student Marks:", marks)
    st.write("Student Grade:", grade)