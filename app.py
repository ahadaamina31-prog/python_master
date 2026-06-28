import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Python Learning App",
    page_icon="🐍",
    layout="wide"
)

# Title
st.title("🐍 Python Learning App")
st.subheader("Learn Python in an Easy Way")

# Welcome Message
st.write("""
Welcome to my Python Learning App.

This application helps students:
- Learn Python Basics
- Practice Programs
- Take Simple Quizzes
- Get Project Ideas
- Prepare for Interviews
""")

# Sidebar Menu
menu = st.sidebar.selectbox(
    "Select Option",
    ["Home", "Python Basics", "Quiz", "Projects"]
)

# Home Page
if menu == "Home":
    st.header("Home")
    st.write("Welcome! Start learning Python step by step.")

# Python Basics
elif menu == "Python Basics":
    st.header("Python Basics")

    topic = st.selectbox(
        "Choose Topic",
        ["Variables", "Loops", "Functions", "Lists", "Dictionaries", "Tuples"]
    )

    if topic == "Variables":
        st.code("""
name = "Amina"
age = 20

print(name)
print(age)
""", language="python")
        st.write("Variables are used to store data.")

    elif topic == "Loops":
        st.code("""
for i in range(5):
    print(i)
""", language="python")
        st.write("Loops are used to repeat tasks.")

    elif topic == "Functions":
        st.code("""
def greet():
    print("Hello")

greet()
""", language="python")
        st.write("Functions help organize code into reusable blocks.")

    elif topic == "Lists":
        st.code("""
numbers = [10, 20, 30, 40]

for n in numbers:
    print(n)
""", language="python")
        st.write("Lists are used to store multiple values.")

    elif topic == "Dictionaries":
        st.code("""
student = {
    "name": "Amina",
    "age": 20
}

print(student["name"])
""", language="python")
        st.write("Dictionaries store data in key-value pairs.")

    elif topic == "Tuples":
        st.code("""
numbers = (10, 20, 30)

print(numbers[0])
""", language="python")
        st.write("Tuples are similar to lists but cannot be changed.")

# Quiz Section
elif menu == "Quiz":
    st.header("Python Quiz")

    if "score" not in st.session_state:
        st.session_state.score = 0

    q1 = st.radio("1. What is the output of print(5 + 5)?",
                  ["55", "10", "Error"])

    q2 = st.radio("2. Which keyword is used to create a function in Python?",
                  ["function", "def", "fun"])

    q3 = st.radio("3. Which data type is immutable?",
                  ["List", "Dictionary", "Tuple"])

    q4 = st.radio("4. What symbol is used for comments in Python?",
                  ["//", "#", "--"])

    q5 = st.radio("5. Which loop is used when number of iterations is known?",
                  ["for loop", "while loop", "do-while loop"])

    q6 = st.radio("6. What is the correct file extension of Python?",
                  [".pyth", ".pt", ".py"])

    q7 = st.radio("7. Which keyword is used for condition checking?",
                  ["if", "for", "def"])

    q8 = st.radio("8. What does len() function do?",
                  ["Adds numbers", "Finds length", "Deletes item"])

    q9 = st.radio("9. Which data structure uses key-value pairs?",
                  ["List", "Tuple", "Dictionary"])

    q10 = st.radio("10. What is correct way to print in Python?",
                   ["echo()", "print()", "printf()"])

    if st.button("Submit Quiz"):

        st.session_state.score = 0

        if q1 == "10":
            st.session_state.score += 1
        if q2 == "def":
            st.session_state.score += 1
        if q3 == "Tuple":
            st.session_state.score += 1
        if q4 == "#":
            st.session_state.score += 1
        if q5 == "for loop":
            st.session_state.score += 1
        if q6 == ".py":
            st.session_state.score += 1
        if q7 == "if":
            st.session_state.score += 1
        if q8 == "Finds length":
            st.session_state.score += 1
        if q9 == "Dictionary":
            st.session_state.score += 1
        if q10 == "print()":
            st.session_state.score += 1

        st.success(f"Your Score: {st.session_state.score}/10")

# Projects Section
elif menu == "Projects":
    st.header("Python Project Ideas")

    st.write("""
1. Calculator  
2. Student Management System  
3. Library Management System  
4. Data Entry System  
5. Expense Tracker  
""")