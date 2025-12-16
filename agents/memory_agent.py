import datetime
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer  

class MemoryAgent:
    def __init__(self):
        self.memory_store = []
        self.vector_index = None
        self.text_to_embedding = {}  # Maps text to its vector
        
        # Initialize embedding model (small model for demo)
        try:
            self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
            self.embedding_dim = 384  # Dimension for the model above
        except:
            # Fallback: simple TF-IDF like embedding
            print("Note: Using simple embedding fallback")
            self.embedding_model = None
            self.embedding_dim = 100
    
    def _get_embedding(self, text):
        """Convert text to vector embedding."""
        if self.embedding_model:
            return self.embedding_model.encode([text])[0]
        else:
            # Simple fallback: random embeddings (for demo)
            return np.random.randn(self.embedding_dim).astype('float32')
    
    def store(self, topic, facts, source_agent="", confidence=1.0):
        memory_entry = {
            "timestamp": datetime.datetime.now().isoformat(),
            "topic": topic,
            "facts": facts,
            "source_agent": source_agent,
            "confidence": confidence
        }
        self.memory_store.append(memory_entry)
        
        # Store embedding for vector search
        text_to_embed = f"{topic} {facts}"
        embedding = self._get_embedding(text_to_embed)
        
        if self.vector_index is None:
            self.vector_index = faiss.IndexFlatL2(self.embedding_dim)
        
        # Add to vector index
        embedding = embedding.reshape(1, -1)
        self.vector_index.add(embedding)
        self.text_to_embedding[len(self.memory_store)-1] = embedding
        
        return f"Stored: '{facts}' under topic '{topic}' (with vector embedding)"
    
    def search_by_vector(self, query, k=3):
        """Search memories using vector similarity."""
        if not self.memory_store or self.vector_index is None:
            return []
        
        query_embedding = self._get_embedding(query)
        query_embedding = query_embedding.reshape(1, -1)
        
        # Search for k nearest neighbors
        distances, indices = self.vector_index.search(query_embedding, k)
        
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.memory_store) and idx >= 0:
                entry = self.memory_store[idx].copy()
                entry["similarity_score"] = 1.0 / (1.0 + distance)  # Convert distance to similarity
                results.append(entry)
        
        # Sort by similarity (highest first)
        results.sort(key=lambda x: x["similarity_score"], reverse=True)
        return results
    
    # Keep your existing search_by_topic, search_by_keyword methods
    def search_by_topic(self, topic):
        result = []
        for stuff in self.memory_store:
            if topic.lower() in stuff["topic"].lower():
                result.append(stuff)
        return result
    
    def search_by_keyword(self, keyword):
        result = []
        for stuff in self.memory_store:
            if (keyword.lower() in stuff["topic"].lower() or 
                keyword.lower() in stuff["facts"].lower()):
                result.append(stuff)
        return result
    
    def search_hybrid(self, query, k=3):
        """Combine keyword and vector search."""
        keyword_results = self.search_by_keyword(query)
        vector_results = self.search_by_vector(query, k)
        
        # Combine and deduplicate
        all_results = []
        seen_texts = set()
        
        for result in keyword_results + vector_results:
            text_key = result["topic"] + result["facts"]
            if text_key not in seen_texts:
                seen_texts.add(text_key)
                all_results.append(result)
        
        return all_results
    
    def get_all_memories(self):
        return self.memory_store
    
    def introduction(self):
        return "I am the Memory Agent with vector search capabilities."