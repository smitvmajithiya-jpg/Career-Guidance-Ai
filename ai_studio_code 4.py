# Add this code above your chat input to give users ideas:
st.write("Ask me about:")
btn_cols = st.columns(3)
if btn_cols[0].button("Analyze my skills"):
    prompt = "Based on my background in [Your Field], what are my most marketable skills?"
if btn_cols[1].button("Find my work values"):
    prompt = "I'm feeling burnt out. Can you analyze my thoughts to see what kind of work culture I actually need?"
if btn_cols[2].button("Create a roadmap"):
    prompt = "I want to become a [Job Title]. What 'Important Things' should I learn first?"