import streamlit as st
from tic_tac_toe import ai_move, check_winner, is_draw

# Initialize session state for board
if "board" not in st.session_state:
    st.session_state.board = [" "] * 9
    st.session_state.game_over = False
    st.session_state.result = ""

# Title
st.title("🎮 Tic-Tac-Toe with AI (Minimax)")
st.markdown("You play as ❌, AI plays as ⭕")

# Display board as buttons
cols = st.columns(3)
for i in range(3):
    for j in range(3):
        idx = i * 3 + j
        with cols[j]:
            if st.button(st.session_state.board[idx] if st.session_state.board[idx] != " " else " ", key=idx, use_container_width=True) and not st.session_state.game_over:
                if st.session_state.board[idx] == " ":
                    st.session_state.board[idx] = "X"
                    if check_winner(st.session_state.board, "X"):
                        st.session_state.game_over = True
                        st.session_state.result = "🎉 You win!"
                    elif not is_draw(st.session_state.board):
                        st.session_state.board = ai_move(st.session_state.board)
                        if check_winner(st.session_state.board, "O"):
                            st.session_state.game_over = True
                            st.session_state.result = "🤖 AI wins!"
                    if is_draw(st.session_state.board) and not st.session_state.result:
                        st.session_state.game_over = True
                        st.session_state.result = "It's a draw!"

# Game status
if st.session_state.result:
    st.markdown(f"### {st.session_state.result}")

# Reset button
if st.button("🔄 Restart Game"):
    st.session_state.board = [" "] * 9
    st.session_state.game_over = False
    st.session_state.result = ""
