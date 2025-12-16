import streamlit as st
import datetime
import os
from coordinator_agent import Coordinator

# Page configuration
st.set_page_config(
    page_title="Multi-Agent System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .agent-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 0.5rem;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 0.25rem;
    }
    .research-badge { background-color: #e3f2fd; color: #1976d2; }
    .analysis-badge { background-color: #f3e5f5; color: #7b1fa2; }
    .memory-badge { background-color: #e8f5e9; color: #388e3c; }
    .coordinator-badge { background-color: #fff3e0; color: #f57c00; }
    .message-box {
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #2196f3;
    }
    .agent-message {
        background-color: #f5f5f5;
        border-left: 4px solid #757575;
    }
    .stButton>button {
        width: 100%;
        background-color: #2196f3;
        color: white;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

# Get Groq API key from environment variable or use default
GROQ_API_KEY = os.getenv('GROQ_API_KEY', '')

# Initialize session state
if 'coordinator' not in st.session_state:
    st.session_state.coordinator = Coordinator(groq_api_key=GROQ_API_KEY)
    st.session_state.conversation_history = []
    st.session_state.memory_count = 0

# Sidebar
with st.sidebar:
    st.title("🤖 Agent System")
    st.markdown("---")
    
    # Agent information
    st.subheader("Available Agents")
    st.markdown("""
    - **Research Agent**: Searches knowledge base + LLM (Groq)
    - **Analysis Agent**: Compares and analyzes data
    - **Memory Agent**: Stores and retrieves memories
    - **Coordinator**: Routes queries to appropriate agents
    """)
    
    # Show LLM status
    groq_status = "✅ Enabled" if GROQ_API_KEY else "❌ Disabled"
    st.caption(f"LLM Status: {groq_status}")
    
    # Debug: Check if Groq client is initialized
    if hasattr(st.session_state.coordinator, 'research_agent'):
        groq_client_status = "✅ Initialized" if st.session_state.coordinator.research_agent.groq_client else "❌ Not Initialized"
        st.caption(f"Groq Client: {groq_client_status}")
    
    st.markdown("---")
    
    # Statistics
    st.subheader("📊 Statistics")
    st.metric("Total Conversations", len(st.session_state.conversation_history))
    st.metric("Memories Stored", len(st.session_state.coordinator.memory_agent.get_all_memories()))
    
    st.markdown("---")
    
    # Memory viewer
    st.subheader("💾 Memory Store")
    memories = st.session_state.coordinator.memory_agent.get_all_memories()
    if memories:
        with st.expander(f"View {len(memories)} memories"):
            for i, memory in enumerate(memories[-10:], 1):  # Show last 10
                st.markdown(f"**{i}. {memory['topic']}**")
                st.caption(f"Source: {memory['source_agent']} | {memory['timestamp'][:19]}")
                st.text(memory['facts'][:100] + "..." if len(memory['facts']) > 100 else memory['facts'])
    else:
        st.info("No memories stored yet")
    
    st.markdown("---")
    
    # Clear conversation button
    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.conversation_history = []
        st.rerun()
    
    # Example queries
    st.subheader("💡 Example Queries")
    example_queries = [
        "What are neural networks?",
        "Compare CNN vs RNN",
        "Find information about transformers",
        "What did we discuss earlier?",
        "Analyze machine learning optimizers",
        "Rank different neural network types"
    ]
    
    for query in example_queries:
        if st.button(query, key=f"example_{query}", use_container_width=True):
            st.session_state.example_query = query
            st.rerun()

# Main content area
st.markdown('<div class="main-header">🤖 Multi-Agent System Interface</div>', unsafe_allow_html=True)

# Introduction
st.info("""
Welcome! This is an interactive multi-agent system. You can ask questions about machine learning, 
neural networks, and more. The system will automatically route your query to the appropriate agent(s).
The Research Agent now uses Groq LLM when the knowledge base doesn't have the answer.
""")

# Query input section
col1, col2 = st.columns([4, 1])

with col1:
    # Check if example query was selected
    default_query = st.session_state.get('example_query', '')
    if default_query:
        user_query = st.text_input(
            "Enter your query:",
            value=default_query,
            key="query_input",
            placeholder="e.g., What are neural networks? or Compare CNN vs RNN"
        )
        # Clear the example query after using it
        if 'example_query' in st.session_state:
            del st.session_state.example_query
    else:
        user_query = st.text_input(
            "Enter your query:",
            value="",
            key="query_input",
            placeholder="e.g., What are neural networks? or Compare CNN vs RNN"
        )

with col2:
    submit_button = st.button("🚀 Submit", type="primary", use_container_width=True)

# Process query
if submit_button and user_query:
    with st.spinner("Processing your query..."):
        # Add user message to history
        st.session_state.conversation_history.append({
            "role": "user",
            "content": user_query,
            "timestamp": datetime.datetime.now().isoformat()
        })
        
        try:
            # Get response from coordinator
            response = st.session_state.coordinator.handle_query(user_query)
            
            # Add agent response to history
            st.session_state.conversation_history.append({
                "role": "assistant",
                "content": response,
                "timestamp": datetime.datetime.now().isoformat()
            })
        except Exception as e:
            import traceback
            error_msg = f"Error processing query: {str(e)}\n\nTraceback:\n{traceback.format_exc()}"
            st.error(f"❌ Error: {error_msg}")
            st.session_state.conversation_history.append({
                "role": "assistant",
                "content": f"I encountered an error: {str(e)}",
                "timestamp": datetime.datetime.now().isoformat()
            })
        
        st.rerun()

# Display conversation history
if st.session_state.conversation_history:
    st.markdown("---")
    st.subheader("💬 Conversation History")
    
    for i, message in enumerate(st.session_state.conversation_history):
        if message["role"] == "user":
            st.markdown(f"""
            <div class="message-box user-message">
                <strong>👤 You:</strong><br>
                {message["content"]}
            </div>
            """, unsafe_allow_html=True)
        else:
            # Detect which agent was used based on response content
            agent_badge = ""
            if "Research Results" in message["content"]:
                agent_badge = '<span class="agent-badge research-badge">Research Agent</span>'
            elif "Analysis" in message["content"] or "Comparison" in message["content"]:
                agent_badge = '<span class="agent-badge analysis-badge">Analysis Agent</span>'
            elif "memory" in message["content"].lower() or "previous" in message["content"].lower():
                agent_badge = '<span class="agent-badge memory-badge">Memory Agent</span>'
            else:
                agent_badge = '<span class="agent-badge coordinator-badge">Coordinator</span>'
            
            st.markdown(f"""
            <div class="message-box agent-message">
                <strong>🤖 Assistant</strong> {agent_badge}<br>
                {message["content"].replace(chr(10), '<br>')}
            </div>
            """, unsafe_allow_html=True)
        
        # Show timestamp
        timestamp = datetime.datetime.fromisoformat(message["timestamp"])
        st.caption(f"🕐 {timestamp.strftime('%Y-%m-%d %H:%M:%S')}")
        st.markdown("<br>", unsafe_allow_html=True)

# Quick actions section
st.markdown("---")
st.subheader("⚡ Quick Actions")

col1, col2, col3, col4 = st.columns(4)

with col1:
    if st.button("🔍 Test Research", use_container_width=True):
        test_query = "What are neural networks?"
        st.session_state.example_query = test_query
        st.rerun()

with col2:
    if st.button("📊 Test Analysis", use_container_width=True):
        test_query = "Compare CNN vs RNN"
        st.session_state.example_query = test_query
        st.rerun()

with col3:
    if st.button("💾 View Memory", use_container_width=True):
        test_query = "What did we discuss earlier?"
        st.session_state.example_query = test_query
        st.rerun()

with col4:
    if st.button("🔄 Reset System", use_container_width=True):
        st.session_state.coordinator = Coordinator(groq_api_key=GROQ_API_KEY)
        st.session_state.conversation_history = []
        st.success("System reset successfully!")
        st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; padding: 2rem;'>
    <p>Multi-Agent System with Research, Analysis, and Memory Agents</p>
    <p>Powered by Streamlit 🤖</p>
</div>
""", unsafe_allow_html=True)

