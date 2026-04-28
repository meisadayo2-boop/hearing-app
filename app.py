import streamlit as st

st.title("Hearing Support App")

high = st.slider("高音強調", -5, 5, 0)

if st.button("再生"):
    if high > 2:
        st.audio("high.wav")
    else:
        st.audio("normal.wav")
