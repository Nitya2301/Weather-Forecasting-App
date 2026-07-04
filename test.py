import streamlit as st

st.title("Test")

st.markdown(
    "<h1 style='color:red'>HELLO</h1>",
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style="
        background:#1e88e5;
        color:white;
        padding:20px;
        border-radius:10px;
    ">
        This is a test card
    </div>
    """,
    unsafe_allow_html=True,
)