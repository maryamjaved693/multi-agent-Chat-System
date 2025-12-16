import datetime
from agents.research_agent import ResearchAgent
from agents.analysis_agent import AnalysisAgent
from agents.memory_agent import MemoryAgent

class Coordinator:
    def __init__(self, groq_api_key=None):
        # Initialize all agents
        self.research_agent = ResearchAgent(groq_api_key=groq_api_key)
        self.analysis_agent = AnalysisAgent()
        self.memory_agent = MemoryAgent()
        
        # Track conversation
        self.conversation_history = []
        
        # Keywords to detect task types
        self.research_keywords = ["find", "search", "what is", "information about", "research"]
        self.analysis_keywords = ["analyze", "compare", "versus", "vs", "better", "best", "pros cons", "rank"]
        self.memory_keywords = ["remember", "earlier", "before", "discussed", "learned", "what did we"]
        
    def _log(self, message):
        """Simple logging for tracing agent activities."""
        print(f"[Coordinator] {message}")
        
    def _check_memory_first(self, query):
        """Check if we already discussed this topic using hybrid search."""
        self._log(f"Checking memory for: '{query}' (hybrid search)")
        
        # Use vector similarity search
        vector_results = self.memory_agent.search_by_vector(query, k=2)
        
        if vector_results:
            self._log(f"Found {len(vector_results)} similar memories via vector search")
            return vector_results
        
        # Fallback to keyword search
        keyword_results = self.memory_agent.search_by_keyword(query)
        return keyword_results
    
    def _classify_query(self, query):
        """Determine what type of query this is."""
        query_lower = query.lower()
        
        # Check for memory questions first
        if any(keyword in query_lower for keyword in self.memory_keywords):
            return "memory"
        
        # Check if both research and analysis are needed
        research_needed = any(keyword in query_lower for keyword in self.research_keywords)
        analysis_needed = any(keyword in query_lower for keyword in self.analysis_keywords)
        
        if research_needed and analysis_needed:
            return "research_analysis"
        elif research_needed:
            return "research"
        elif analysis_needed:
            return "analysis"
        else:
            # Default to research for general questions
            return "research"
    
    def handle_query(self, user_query):
        """Main method to handle user queries."""
        self._log(f"Received query: '{user_query}'")
        
        # Add to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": user_query,
            "timestamp": datetime.datetime.now().isoformat()
        })
        
        # Step 1: Check memory first
        memory_results = self._check_memory_first(user_query)
        if memory_results and "what did" in user_query.lower():
            self._log("Found relevant memory, retrieving...")
            response = "Based on our previous discussion:\n"
            for result in memory_results[:3]:  # Limit to 3 most relevant
                response += f"- {result['facts']} (topic: {result['topic']})\n"
            return response
        
        # Step 2: Classify the query
        query_type = self._classify_query(user_query)
        self._log(f"Query classified as: {query_type}")
        
        # Step 3: Route to appropriate agents
        if query_type == "memory":
            # Should have been caught above, but handle anyway
            if memory_results:
                response = "From memory:\n"
                for result in memory_results:
                    response += f"- {result['facts']}\n"
                return response
            else:
                return "I don't have any memory of discussing this topic before."
        
        elif query_type == "research":
            self._log("Routing to Research Agent")
            results = self.research_agent.search(user_query)
            
            # Store in memory (skip error messages)
            if results and isinstance(results, list):
                for fact in results:
                    if "No specific data" not in fact and "Unable to retrieve" not in fact and "Please configure" not in fact:
                        self.memory_agent.store(user_query, fact, "ResearchAgent")
            
            response = "Research Results:\n"
            for i, fact in enumerate(results, 1):
                response += f"{i}. {fact}\n"
            return response
        
        elif query_type == "analysis":
            self._log("Analysis query detected, but needs data first.")
            return "I need some data to analyze. Please ask a research question first or provide data."
        
        elif query_type == "research_analysis":
            self._log("Complex query: Research -> Analysis workflow")
            
            # Step A: Extract research part
            research_query = user_query
            if "analyze" in user_query.lower():
                # Simple extraction: take text before "analyze"
                parts = user_query.lower().split("analyze")
                if len(parts) > 1:
                    research_query = parts[0]
            
            self._log(f"Research sub-query: '{research_query}'")
            
            # Step B: Research
            research_results = self.research_agent.search(research_query)
            self._log(f"Research found {len(research_results)} items")
            
            # Step C: Analyze
            analysis_type = self.analysis_agent.detect_analysis_type(user_query)
            self._log(f"Analysis type: {analysis_type}")
            
            analysis_results = self.analysis_agent.analyze(research_results, analysis_type)
            
            # Step D: Store in memory
            summary = f"Analysis of {research_query}: {analysis_type}"
            self.memory_agent.store("analysis_result", summary, "Coordinator")
            for fact in research_results:
                if "No specific data" not in fact and "Unable to retrieve" not in fact and "Please configure" not in fact:
                    self.memory_agent.store(research_query, fact, "ResearchAgent")
            
            # Step E: Combine response
            response = "Here's my analysis:\n\n"
            response += "Research Findings:\n"
            for i, fact in enumerate(research_results[:5], 1):
                response += f"{i}. {fact}\n"
            
            response += "\nAnalysis:\n"
            response += analysis_results
            
            return response
        
        else:
            return "I'm not sure how to handle that query. Can you rephrase?"
    
    def get_conversation_history(self):
        """Return the conversation history."""
        return self.conversation_history
    
    def introduce(self):
        return "I am the Coordinator Agent. I manage the research, analysis, and memory agents."
    
