import streamlit as st

# Title
st.title("📘 Database MCQ Quiz")

# Define questions, options, correct answers, and explanations
quiz = [
    {
        "question": "Which normal form eliminates partial dependency?",
        "options": ["1NF", "2NF", "3NF", "BCNF"],
        "answer": "2NF",
        "explanation": "2NF removes partial dependency, meaning no non-prime attribute depends only on part of a candidate key."
    },
    {
        "question": "Which key uniquely identifies each record in a relation?",
        "options": ["Foreign Key", "Primary Key", "Candidate Key", "Super Key"],
        "answer": "Primary Key",
        "explanation": "A primary key uniquely identifies each row in a table and cannot have NULL values."
    },
    {
        "question": "Which command is used to remove a table from a database?",
        "options": ["DELETE", "REMOVE", "DROP", "TRUNCATE"],
        "answer": "DROP",
        "explanation": "DROP command permanently deletes the table schema and all of its data."
    },
    {
        "question": "Which SQL clause is used to filter records?",
        "options": ["SELECT", "WHERE", "GROUP BY", "ORDER BY"],
        "answer": "WHERE",
        "explanation": "The WHERE clause is used to filter rows based on a condition."
    },
    {
        "question": "Which dependency is removed in BCNF?",
        "options": ["Partial Dependency", "Transitive Dependency", "Multi-valued Dependency", "Functional Dependency"],
        "answer": "Functional Dependency",
        "explanation": "BCNF ensures every functional dependency has a superkey as the determinant."
    }
]

# Track score
score = 0

# Session state to track quiz progress
if "submitted" not in st.session_state:
    st.session_state.submitted = [False] * len(quiz)

# Display quiz
for i, q in enumerate(quiz):
    st.subheader(f"Q{i+1}: {q['question']}")
    user_answer = st.radio("Choose an option:", q["options"], key=i)
    
    if st.button(f"Submit Q{i+1}", key=f"submit{i}"):
        st.session_state.submitted[i] = True
        if user_answer == q["answer"]:
            st.success("✅ Correct!")
            st.info(f"Explanation: {q['explanation']}")
            score += 1
        else:
            st.error("❌ Wrong answer. Try again!")

st.write("---")
if all(st.session_state.submitted):
    st.subheader(f"🎯 Your Final Score: {score} / {len(quiz)}")
