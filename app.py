import streamlit as st
import pandas as pd

from energy_analysis import preprocess, generate_recommendations
from chat_assistant import ask_energy_bot

st.set_page_config(page_title="Energy Assistant", layout="centered")
st.title("⚡ AI Energy Management Dashboard (Offline)")

uploaded = st.file_uploader("Upload household energy CSV", type="csv")

if uploaded:
    data = pd.read_csv(uploaded)
    data = preprocess(data)

    st.subheader("📊 Recent Usage")
    st.line_chart(data.set_index('timestamp')['usage_kwh'])

    st.subheader("✅ Smart Recommendations")
    recs = generate_recommendations(data)
    for r in recs:
        st.success(r)

    st.subheader("💬 Ask Energy Assistant")
    if "history" not in st.session_state:
        st.session_state.history = []

    user_q = st.text_input("Ask me anything about your energy usage 👇")
    if user_q:
        st.session_state.history.append({"role": "user", "content": user_q})
        response = ask_energy_bot(user_q, data, recs)
        st.session_state.history.append({"role": "assistant", "content": response})

    for msg in st.session_state.history:
        if msg["role"] == "user":
            st.markdown(f"**You:** {msg['content']}")
        else:
            st.markdown(f"**Assistant:** {msg['content']}")
