import json # Add this at the top of your file

# --- Inside your 'if prompt' block, replace the AI Response Logic with this: ---

with st.chat_message("assistant"):
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + 
                 [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
    )
    
    raw_content = response.choices[0].message.content
    
    # Split the conversation from the Data
    if "|||" in raw_content:
        chat_text, json_data = raw_content.split("|||")
        try:
            # Clean up the JSON and parse it
            data = json.loads(json_data.strip())
            
            # Update the Sidebar/Dashboard State
            st.session_state.analysis["detected_skills"] = ", ".join(data.get("skills", []))
            st.session_state.analysis["core_values"] = ", ".join(data.get("values", []))
            st.session_state.analysis["suggested_paths"] = ", ".join(data.get("paths", []))
            st.session_state.analysis["growth_roadmap"] = data.get("roadmap", "")
        except:
            chat_text = raw_content # Fallback if JSON fails
    else:
        chat_text = raw_content

    st.markdown(chat_text)
    st.session_state.messages.append({"role": "assistant", "content": chat_text})