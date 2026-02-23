import streamlit as st

st.title("はじめての Streamlit アプリ")
st.write("GitHub から実行しています！")

number = st.slider("数字を選んでください", 0, 100, 50)
st.write("選んだ数字:", number)
