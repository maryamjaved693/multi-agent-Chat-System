# Multi-Agent System with Streamlit UI

An interactive multi-agent system that coordinates research, analysis, and memory agents to answer queries about machine learning and neural networks.

## Features

- **Research Agent**: Searches a knowledge base for information + uses Groq LLM for queries not in the knowledge base
- **Analysis Agent**: Compares, ranks, and analyzes data
- **Memory Agent**: Stores and retrieves memories using vector similarity search
- **Coordinator Agent**: Routes queries to appropriate agents
- **Interactive Streamlit UI**: Beautiful, user-friendly web interface
- **LLM Integration**: Powered by Groq for fast, accurate responses

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up Groq API Key (required for LLM features):
```bash
# Option 1: Export as environment variable
export GROQ_API_KEY="your-groq-api-key-here"

# Option 2: Create a .env file (recommended)
echo "GROQ_API_KEY=your-groq-api-key-here" > .env
```

**Note**: Get your API key from [Groq Console](https://console.groq.com/). The API key is required for the Research Agent to use LLM when the knowledge base doesn't have answers.

⚠️ **Security**: Never commit API keys to version control! See [SECURITY.md](SECURITY.md) for details on managing secrets and removing them from git history if accidentally committed.

## Running the Application

### Option 1: Streamlit UI (Local)

Launch the interactive web interface:

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Option 2: Docker (Recommended for Production)

#### Using Docker Compose

```bash
# Set API key as environment variable
export GROQ_API_KEY="your-groq-api-key-here"

# Then run docker-compose
docker-compose up --build
```

The application will be available at `http://localhost:8501`

#### Using Docker directly

```bash
# Build the image
docker build -t multi-agent-system .

# Run the container with API key
docker run -p 8501:8501 -e GROQ_API_KEY="your-groq-api-key-here" multi-agent-system
```

The application will be available at `http://localhost:8501`

## Usage

### Using the Streamlit Interface

1. **Enter Queries**: Type your question in the input field
2. **Submit**: Click the "Submit" button or press Enter
3. **View Results**: See responses from the appropriate agent(s)
4. **View History**: Scroll through conversation history
5. **Check Memory**: View stored memories in the sidebar
6. **Quick Actions**: Use example queries to test different agent types

### Example Queries

- **Research**: "What are neural networks?"
- **Analysis**: "Compare CNN vs RNN"
- **Memory**: "What did we discuss earlier?"
- **Complex**: "Find and analyze machine learning optimizers"

### Agent Types

The system automatically routes queries to:
- **Research Agent**: For information retrieval queries
- **Analysis Agent**: For comparison, ranking, and analysis queries
- **Memory Agent**: For queries about previous conversations
- **Coordinator**: For complex queries requiring multiple agents

## Project Structure

```
.
├── app.py                  # Streamlit web interface
├── coordinator_agent.py    # Main coordinator that routes queries
├── agents/
│   ├── research_agent.py   # Research and information retrieval
│   ├── analysis_agent.py   # Data analysis and comparison
│   └── memory_agent.py     # Memory storage with vector search
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker configuration
├── docker-compose.yml      # Docker Compose configuration
├── .gitignore             # Git ignore file
└── README.md              # This file
```

## Features of the UI

- **Real-time Conversation**: See your conversation history in real-time
- **Agent Badges**: Visual indicators showing which agent processed your query
- **Memory Viewer**: Browse stored memories in the sidebar
- **Statistics**: View conversation and memory statistics
- **Example Queries**: Quick access to test different query types
- **Responsive Design**: Works on different screen sizes

## Technical Details

- Uses FAISS for vector similarity search
- Sentence Transformers for embeddings
- Streamlit for the web interface
- Hybrid search (vector + keyword) for memory retrieval
- Groq LLM (Llama 3.1 70B) for enhanced research capabilities
- Fallback mechanism: Knowledge base → Groq LLM → Error message

## License

This project is part of a multi-agent system assignment.

