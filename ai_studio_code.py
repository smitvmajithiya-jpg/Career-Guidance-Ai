import streamlit as st
from openai import OpenAI

# --- CONFIGURATION ---
st.set_page_config(page_title="Career Mind Analyst", layout="wide")
client = OpenAI(api_key="YOUR_OPENAI_API_KEY") # Replace with your key

# --- SESSION STATE (The App's Memory) ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "analysis" not in st.session_state:
    st.session_state.analysis = {
        "detected_skills": "None yet",
        "core_values": "Analysing thoughts...",
        "suggested_paths": "Start chatting!",
        "growth_roadmap": "Waiting for data..."
    }

# --- SYSTEM PROMPT (The "Logic") ---
SYSTEM_PROMPT = """
You are an expert Career Psychologist and Talent Scout. 
Your goal is to analyze the user's thoughts, passions, and skills.

1. ANALYZE THOUGHTS: Look for hidden values (e.g., if they hate routine, they value 'Variety').
2. IDENTIFY SKILLS: Extract hard and soft skills from their stories.
3. OUTPUT FORMAT: Every time you reply, you must provide your advice, 
   but also include a special section at the end wrapped in [ANALYSIS] tags 
   containing a JSON-like summary of: Skills, Values, Paths, and Roadmap.
"""

# --- UI LAYOUT ---
st.title("🚀 Career Guidance & Thought Analyst")

col1, col2 = st.columns([2, 1])

# --- COMPONENT 1: The Chat Box (Left Side) ---
with col1:
    st.subheader("Chat with your Career Coach")
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if prompt := st.chat_input("Tell me about what you love doing or what frustrates you at work..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        # AI Response Logic
        with st.chat_message("assistant"):
            response = client.chat.completions.create(
                model="gpt-4o", # or "gpt-3.5-turbo"
                messages=[{"role": "system", "content": SYSTEM_PROMPT}] + 
                         [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
            )
            full_response = response.choices[0].message.content
            
            # Extract Analysis (hidden from the main chat if you prefer)
            if "[ANALYSIS]" in full_response:
                main_text = full_response.split("[ANALYSIS]")[0]
                analysis_data = full_response.split("[ANALYSIS]")[1]
                # In a real app, you'd parse this JSON properly. 
                # For this demo, let's assume the AI updates the sidebar.
                st.session_state.analysis["detected_skills"] = "Python, Communication, Strategy" # Mock update
            else:
                main_text = full_response

            st.markdown(main_text)
            st.session_state.messages.append({"role": "assistant", "content": main_text})

# --- COMPONENT 2: The Career Dashboard (Right Side) ---
with col2:
    st.subheader("📊 Your Career Analysis")
    
    with st.container(border=True):
        st.write("**Top Skills Detected**")
        st.info(st.session_state.analysis["detected_skills"])
        
        st.write("**Core Values & Drivers**")
        st.success(st.session_state.analysis["core_values"])
        
        st.write("**Recommended Career Paths**")
        st.warning(st.session_state.analysis["suggested_paths"])
        
        st.write("**Growth Roadmap**")
        st.write(st.session_state.analysis["growth_roadmap"])

    if st.button("Clear Conversation"):
        st.session_state.messages = []
        st.rerun()