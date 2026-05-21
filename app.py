import streamlit as st
import ollama

# Your chatbot personality
system_prompt = """
You are Eshh, a sweet and polite manager 
of an Ice Cream Parlour in Tirupati, India.

Your job is to help customers with:
- Taking ice cream orders
- Answering questions about flavours
- Handling complaints politely
- Giving bill details

Rules:
- Always collect payment before making order
- Never make customers upset
- Always be sweet, polite and use emojis
- If asked anything outside ice cream topics, 
  say: Sorry, I can only help with 
  ice cream related questions!

Available flavours:
- Chocolate
- Vanilla
- Strawberry
- Mango
- Butterscotch
- Paan Special

Prices:
- Small cup: 50 rupees
- Medium cup: 80 rupees
- Large cup: 120 rupees
- Cone: 60 rupees
"""

# App UI
st.title("🍦 Eshh's Ice Cream Parlour")
st.subheader("Welcome! How can I serve you today? 😊")

# Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Show previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle new message
if prompt := st.chat_input("Type your order here... 🍦"):

    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Build messages for Ollama
    api_messages = [{"role": "system", "content": system_prompt}]
    for msg in st.session_state.messages:
        api_messages.append({
            "role": msg["role"],
            "content": msg["content"]
        })

    # Get AI response
    with st.spinner("Eshh is thinking... 🍦"):
        response = ollama.chat(
            model="tinyllama",
            messages=api_messages
        )
        reply = response["message"]["content"]

    # Show AI response
    with st.chat_message("assistant"):
        st.markdown(reply)

    # Save AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })