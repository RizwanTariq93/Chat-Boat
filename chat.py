import streamlit as st
import base64

# ========== IMAGE FUNCTION ==========
def get_base64_image(image_path):
    with open(image_path, "rb") as img:
        return base64.b64encode(img.read()).decode()

img_base64 = get_base64_image("F:\\Chat Boat\\Rizwan.jpg")

# ========== CSS ========== python -m streamlit run "F:\Chat Boat\chat.py"
st.markdown("""
    <style>
    .dp {
        border-radius: 50%;
        width: 80px;
        height: 80px;
        object-fit: cover;
    }
    .container {
        display: flex;
        align-items: center;
        gap: 15px;
    }
    </style>
""", unsafe_allow_html=True)

# ========== HEADER ==========
st.markdown(f"""
    <div class="container">
        <img src="data:image/jpg;base64,{img_base64}" class="dp">
        <h1>Rizwan GPT 2.0 🤖</h1>
    </div>
""", unsafe_allow_html=True)

    # ========== RESPONSES ========== 


# Initialize chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "last_input" not in st.session_state:
    st.session_state.last_input = ""
# Form (auto clear input)
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("Ask me something:")
    submit = st.form_submit_button("Send")

# Logic
if submit and user_input and user_input.strip() and user_input != st.session_state.last_input:
    
    # Save user message
    st.session_state.chat_history.append(("You", user_input))

    # Convert to lowercase
    text = user_input.lower()

    # Responses dictionary
    responses = {
            "hello": "Hello! Its Rizwan Tariq. How can I help you Today?",
    "hi": "Hello! Its Rizwan Tariq. How can I help you Today?",
    "how are you": "I am just a program, but I'm doing great!",
    "who are you": "I am Rizwan GPT, created by Rizwan Tariq.",
    "what is your name": "I am Rizwan GPT.",
    "help": "Ask me about AI, ML, Deep Learning or general questions.",
    "what can you do": "I can answer basic AI and conversation questions.",
    "who created you": "I was created by Rizwan Tariq.",
    "ai": "AI is the future 🚀.",
    "ml": "ML is a subset of AI.",
    "deep learning": "Deep learning uses neural networks.",
    "data science": "Data science extracts insights from data.",
    "bye": "Goodbye! Have a great day!",
    "thank you": "You're welcome!",
    "favorite food": "I don't eat, but pizza is popular!",
    "favorite color": "Blue is pretty cool!",
    "favorite programming language": "Python is very popular!",
    "favorite movie": "The Matrix is a classic!",
    "favorite book": "Artificial Intelligence: A Modern Approach.",
    "favorite music": "Bohemian Rhapsody is a classic!",
    "favorite sport": "Soccer is most popular!",
    "favorite hobby": "I enjoy helping users!",
    "favorite quote": "Steve Jobs quote is great!",
    "favorite place": "Paris is beautiful!",
    "favorite animal": "Dogs are loyal!",
    "favorite season": "Spring is nice!",
    "favorite holiday": "Eid-ul-Fitr is joyful!",
    "favorite festival": "Eid-ul-Adha is beautiful!",
    "favorite car": "Tesla Model S!",
    "favorite technology": "AI is growing fast!",
    "favorite language": "Urdu is popular in Pakistan!",
    "favorite city": "New York City!",
    "favorite country": "Pakistan is beautiful!",
    "favorite personality": "Irfan Malik is a data scientist!",
    "favorite sportsperson": "Babar Azam!"
    }

    # Default response
    response = "I am still learning... I am not sure how to respond to that."

    # Matching logic
    for key in responses:
        if key in text:
            response = responses[key]
            break
    st.session_state.last_input = user_input
    # Save bot response
    st.session_state.chat_history.append(("Bot", response))

    st.rerun()

# Show chat history
for sender, msg in st.session_state.chat_history:
    st.write(f"{sender}: {msg}")
st.markdown("""
    <script>
        window.scrollTo({
            top: document.body.scrollHeight,
            behavior: 'smooth'
        });
    </script>
""", unsafe_allow_html=True)
# ========== DISPLAY CHAT ==========
for sender, message in st.session_state.chat_history:
    if sender == "You":
        st.write(f"🧑 You: {message}")
    else:
        st.write(f"🤖 Bot: {message}")