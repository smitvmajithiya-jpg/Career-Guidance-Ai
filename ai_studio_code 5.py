# Replace the roadmap section in col2 with this:
with col2:
    st.subheader("🎯 Action Plan")
    roadmap_text = st.session_state.analysis["growth_roadmap"]
    
    if roadmap_text != "Waiting for data...":
        st.success(f"**Your Next Step:** {roadmap_text}")
        st.progress(40, text="Pathway Completion: 40%") # You can make this dynamic based on skills
        
        # Add a "Skill Gap" checklist
        st.write("**Skills to Acquire:**")
        for s in st.session_state.analysis["detected_skills"].split(","):
            st.checkbox(f"Master {s.strip()}", value=False)