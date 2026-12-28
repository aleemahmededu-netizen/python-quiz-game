import streamlit as st

st.set_page_config(
    page_title="Python Quiz Game",
    page_icon="🐍",
    layout="centered"
)

QUESTIONS = [
    {
        "question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. #", "C. /*", "D. --"],
        "answer": "B"
    },
    {
        "question": "Which function displays output on the screen?",
        "options": ["A. input()", "B. print()", "C. show()", "D. write()"],
        "answer": "B"
    },
    {
        "question": "What is the data type of 3.14?",
        "options": ["A. int", "B. str", "C. float", "D. bool"],
        "answer": "C"
    },
    {
        "question": "Which keyword is used to define a function?",
        "options": ["A. func", "B. define", "C. def", "D. function"],
        "answer": "C"
    },
    {
        "question": "What is the result of 10 // 3?",
        "options": ["A. 3.33", "B. 3", "C. 4", "D. 1"],
        "answer": "B"
    },
    {
        "question": "Which of these is a Python list?",
        "options": ["A. tuple", "B. set", "C. list", "D. string"],
        "answer": "C"
    },
    {
        "question": "What is the result of len('python')?",
        "options": ["A. 5", "B. 6", "C. 7", "D. 4"],
        "answer": "B"
    },
    {
        "question": "Which loop runs while a condition is true?",
        "options": ["A. for", "B. if", "C. while", "D. def"],
        "answer": "C"
    },
    {
        "question": "What is the full form of CPU?",
        "options": [
            "A. Central Processing Unit",
            "B. Computer Personal Unit",
            "C. Central Program Utility",
            "D. Control Processing Unit"
        ],
        "answer": "A"
    },
    {
        "question": "Which keyword is used to check a condition?",
        "options": ["A. if", "B. for", "C. def", "D. import"],
        "answer": "A"
    }
]

def get_grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "F"

def start_quiz():
    st.session_state.started = True
    st.session_state.finished = False
    st.session_state.question_number = 0
    st.session_state.answers = {}

def reset_quiz():
    for key in ["started", "finished", "question_number", "answers", "student_name"]:
        if key in st.session_state:
            del st.session_state[key]

st.title("🐍 Python Quiz Game")
st.caption("Test your Python knowledge with 10 multiple-choice questions.")

if "started" not in st.session_state:
    st.session_state.started = False
if "finished" not in st.session_state:
    st.session_state.finished = False

if not st.session_state.started:
    st.subheader("Welcome!")
    name = st.text_input("Enter your name")
    st.write("**Quiz details**")
    st.write("- 10 multiple-choice questions")
    st.write("- Choose one answer for each question")
    st.write("- Your score, grade, and result will appear at the end")

    if st.button("Start Quiz", type="primary", use_container_width=True):
        if name.strip():
            st.session_state.student_name = name.strip()
            start_quiz()
            st.rerun()
        else:
            st.warning("Please enter your name first.")

elif not st.session_state.finished:
    number = st.session_state.question_number
    question = QUESTIONS[number]

    st.progress((number + 1) / len(QUESTIONS))
    st.write(f"**Question {number + 1} of {len(QUESTIONS)}**")
    st.subheader(question["question"])

    previous_answer = st.session_state.answers.get(number)
    choice_labels = ["Choose an answer"] + question["options"]
    default_index = 0
    if previous_answer:
        for i, option in enumerate(question["options"], start=1):
            if option.startswith(previous_answer + "."):
                default_index = i
                break

    selected = st.radio(
        "Select your answer:",
        choice_labels,
        index=default_index,
        key=f"question_{number}",
        label_visibility="collapsed"
    )

    col1, col2 = st.columns(2)
    with col1:
        if number > 0 and st.button("Previous", use_container_width=True):
            st.session_state.question_number -= 1
            st.rerun()

    with col2:
        button_text = "Finish Quiz" if number == len(QUESTIONS) - 1 else "Next Question"
        if st.button(button_text, type="primary", use_container_width=True):
            if selected == "Choose an answer":
                st.warning("Please select an answer before continuing.")
            else:
                st.session_state.answers[number] = selected[0]
                if number == len(QUESTIONS) - 1:
                    st.session_state.finished = True
                else:
                    st.session_state.question_number += 1
                st.rerun()

else:
    score = 0
    for i, question in enumerate(QUESTIONS):
        if st.session_state.answers.get(i) == question["answer"]:
            score += 1

    percentage = score / len(QUESTIONS) * 100
    grade = get_grade(percentage)
    result = "PASS" if percentage >= 50 else "FAIL"

    st.balloons()
    st.subheader(f"Well done, {st.session_state.student_name}!")
    st.metric("Your score", f"{score} / {len(QUESTIONS)}")
    st.metric("Percentage", f"{percentage:.0f}%")
    st.metric("Grade", grade)
    if result == "PASS":
        st.success("Result: PASS")
    else:
        st.error("Result: FAIL")

    with st.expander("See answer review"):
        for i, question in enumerate(QUESTIONS):
            chosen = st.session_state.answers.get(i, "Not answered")
            correct = question["answer"]
            st.write(f"**Q{i + 1}. {question['question']}**")
            st.write(f"Your answer: {chosen} | Correct answer: {correct}")
            if chosen == correct:
                st.success("Correct")
            else:
                st.error("Incorrect")

    if st.button("Play Again", type="primary", use_container_width=True):
        reset_quiz()
        st.rerun()

st.divider()
st.caption("Python Quiz Game • Practice and improve your Python skills")
