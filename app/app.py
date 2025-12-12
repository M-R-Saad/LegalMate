import streamlit as st
from legal_ai import BangladeshLegalAI

st.set_page_config(page_title="Bangladesh Legal AI Assistant", page_icon="⚖️")

st.title("⚖️ Bangladesh Legal AI Assistant")
st.write("Ask questions about Bangladeshi laws and get AI-powered guidance")

# Initialize AI system
if 'legal_ai' not in st.session_state:
    st.session_state.legal_ai = BangladeshLegalAI()

# Question input
question = st.text_input("Ask your legal question:", 
                        placeholder="e.g., What are my rights as a tenant?")

if question:
    with st.spinner("Searching Bangladeshi laws..."):
        answer, sources = st.session_state.legal_ai.ask_legal_question(question)
    
    st.subheader("Answer:")
    st.write(answer)
    
    if sources:
        st.subheader("Relevant Laws:")
        for i, source in enumerate(sources):
            st.write(f"{i+1}. {source.page_content[:200]}...")

# Sidebar with information
with st.sidebar:
    st.header("About")
    st.write("""
    This AI assistant provides information about:
    - Consumer Rights
    - Tenant/Landlord Laws  
    - Civil Procedures
    - Family Laws
    - And more...
    """)
    
    st.info("⚠️ This is for informational purposes only. Consult a lawyer for legal advice.")