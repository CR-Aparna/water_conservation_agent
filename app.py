import streamlit as st
from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
import os

# 🔐 Gemini API
os.environ['GOOGLE_API_KEY'] = st.secrets["GOOGLE_API_KEY"]
llm = ChatGoogleGenerativeAI(model="models/gemini-1.5-flash-latest", temperature=0.2)

# Collect input from user
st.title("💧 Water Usage Advisor")
st.write("Answer a few quick questions to check your water usage habits and get tips.")

shower_time = st.number_input("1. How long are your showers (in minutes)?", min_value=0, step=1)
brushing = st.selectbox("2. Do you keep the tap running while brushing?", ["yes", "no"])
dishwashing = st.selectbox("3. How do you wash dishes?", ["running tap", "bucket", "dishwasher"])
laundry = st.selectbox("4. How often do you run your washing machine?", ["daily", "weekly", "rarely"])

if st.button("💡 Get My Water Usage Report"):
    # Build the prompt and use LLM
    prompt = (
        "You are a water conservation assistant.\n"
        "Given the following user water habits, assess their total water usage level "
        "as HIGH, MODERATE, or LOW. Then provide 2–3 personalized water-saving suggestions.\n\n"
        f"Shower time: {shower_time} minutes\n"
        f"Brushing habit: {brushing}\n"
        f"Dishwashing method: {dishwashing}\n"
        f"Laundry frequency: {laundry}\n\n"
        "Respond in this format:\n"
        "Score: <High/Moderate/Low>\n"
        "Tips:\n- <tip 1>\n- <tip 2>\n..."
    )

    response = llm.invoke([HumanMessage(content=prompt)])
    output = response.content.strip()
    
    st.subheader("📢 Final Report")
    st.text(output)
