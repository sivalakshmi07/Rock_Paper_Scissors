import streamlit as st
import random

st.set_page_config(page_title="Rock Paper Scissors", layout="centered")
st.title("Rock - Paper - Scissors Game")

st.write("Click anybutton to play against the computer!")

#options
choices=["Rock", "Paper", "Scissors"]

#initialize score state
if "user_score" not in st.session_state:
    st.session_state.user_score=0
if "comp_score" not in st.session_state:
    st.session_state.comp_score=0

#function to determine winner
def determine_winner(user,comp):
    if user==comp:
        return "draw"
    elif (
        (user == "Rock" and comp == "Scissors") or
        (user == "Paper" and comp == "Rock") or
        (user == "Scissors" and comp == "Paper")
    ):
        return "user"
    else:
        return "computer"

#gameplay buttons
col1,col2,col3=st.columns(3)

with col1:
    if st.button("Rock"):
        user_choice="Rock"
        comp_choice=random.choice(choices)
        result=determine_winner(user_choice,comp_choice)

with col2:
    if st.button("Paper"):
        user_choice="Paper"
        comp_choice=random.choice(choices)
        result=determine_winner(user_choice, comp_choice)

with col3:
    if st.button("Scissors"):
        user_choice = "Scissors"
        comp_choice = random.choice(choices)
        result = determine_winner(user_choice, comp_choice)

#display result
if "result" not in st.session_state:
    st.session_state.result= None

if "user_choice" in locals():
    st.write(f"### You chose: **{user_choice}**")
    st.write(f"### Computer chose: **{comp_choice}**")

    if result== "draw":
             st.info("Its a draw")
    elif result== "user":
        st.success("You Win")
        st.session_state.user_score+=1
    else:
        st.error("Computer Wins")
        st.session_state.comp_score+=1

    st.divider()
    st.subheader(" ScoreBoard")
    st.write(f"**Your Score:** {st.session_state.user_score}")
    st.write(f"**Computer Score:** {st.session_state.comp_score}")

# Reset button
if st.button("Restart Game"):
    st.session_state.user_score = 0
    st.session_state.comp_score = 0
    st.experimental_rerun()
        
    
