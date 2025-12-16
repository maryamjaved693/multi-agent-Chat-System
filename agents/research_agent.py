import os
try:
    from groq import Groq
    GROQ_AVAILABLE = True
except ImportError as e:
    print(f"[ResearchAgent] Warning: Groq package not installed. Install with: pip install groq")
    GROQ_AVAILABLE = False
    Groq = None

class ResearchAgent:
    def __init__(self, groq_api_key=None):
        # Initialize Groq client
        self.groq_api_key = groq_api_key or os.getenv('GROQ_API_KEY')
        self.groq_client = None
        
        if not GROQ_AVAILABLE:
            print(f"[ResearchAgent] Groq package not available. Install with: pip install groq")
            return
            
        if self.groq_api_key:
            try:
                print(f"[ResearchAgent] Initializing Groq client with API key: {self.groq_api_key[:10]}...")
                self.groq_client = Groq(api_key=self.groq_api_key)
                print(f"[ResearchAgent] Groq client initialized successfully")
            except Exception as e:
                import traceback
                error_details = f"[ResearchAgent] Warning: Could not initialize Groq client: {e}\n{traceback.format_exc()}"
                print(error_details)
                # Store error for debugging
                self.init_error = str(e)
        else:
            print(f"[ResearchAgent] No Groq API key provided")
        
        self.knowledge_base = {
            # ===== NEURAL NETWORKS (Scenario 1 & 5) =====
            "neural networks": [
                "Convolutional Neural Networks (CNN): Used for image recognition and processing",
                "Recurrent Neural Networks (RNN): Designed for sequential data like text and time series",
                "Transformer Networks: Use attention mechanisms, best for natural language processing",
                "Feedforward Neural Networks: Basic type with no cycles, used for simple classification",
                "Generative Adversarial Networks (GAN): Generate new data similar to training data"
            ],
            
            # ===== TRANSFORMER ARCHITECTURES (Scenario 2) =====
            "transformer architectures": [
                "Encoder-Decoder Architecture: Used in BERT (encoder-only) and GPT (decoder-only)",
                "Multi-Head Attention: Allows model to focus on different parts of input simultaneously",
                "Computational Efficiency: Transformers are highly parallelizable but memory-intensive",
                "Key Trade-offs: Better long-range dependency handling vs higher computational cost",
                "Positional Encoding: Adds sequence information since transformers have no recurrence"
            ],
            
            # ===== REINFORCEMENT LEARNING (Scenario 4) =====
            "reinforcement learning": [
                "Q-Learning: Value-based method, learns action-value function",
                "Deep Q-Networks (DQN): Combines Q-learning with deep neural networks",
                "Policy Gradient Methods: Directly optimize policy function",
                "Actor-Critic Methods: Combine value-based and policy-based approaches",
                "Common Challenges: Sparse rewards, exploration-exploitation tradeoff, sample inefficiency"
            ],
            
            # ===== MACHINE LEARNING OPTIMIZATION =====
            "machine learning optimization": [
                "Gradient Descent: Basic optimizer, updates parameters in opposite direction of gradient",
                "Stochastic Gradient Descent (SGD): Uses mini-batches for faster convergence",
                "Adam: Adaptive Moment Estimation, combines RMSprop and momentum",
                "RMSprop: Adapts learning rate based on moving average of squared gradients",
                "Adagrad: Adapts learning rate per parameter, good for sparse data"
            ],
            
            # ===== MACHINE LEARNING APPROACHES (Scenario 5) =====
            "machine learning approaches": [
                "Supervised Learning: Learns from labeled data (classification, regression)",
                "Unsupervised Learning: Finds patterns in unlabeled data (clustering, dimensionality reduction)",
                "Semi-supervised Learning: Uses both labeled and unlabeled data",
                "Self-supervised Learning: Generates labels from the data itself",
                "Transfer Learning: Uses knowledge from one task to improve another related task"
            ],
            
            # ===== IMAGE PROCESSING (Scenario 5) =====
            "image processing": [
                "Convolutional Neural Networks (CNN) are state-of-the-art for image classification",
                "CNN architectures: LeNet, AlexNet, VGG, ResNet, EfficientNet",
                "Data augmentation techniques improve image model performance",
                "Transfer learning with pre-trained CNNs works well for limited data",
                "Vision Transformers (ViT) are emerging as alternatives to CNNs"
            ]
        }
        
    def search(self, query):
        q_lower = query.lower()
        result = []

        # First, search local knowledge base with improved matching
        for topic, facts in self.knowledge_base.items():
            topic_lower = topic.lower()
            # Simple but effective: check if topic words appear in query or vice versa
            topic_words = topic_lower.split()
            
            # Check if any topic word (longer than 2 chars) appears in the query
            if any(len(word) > 2 and word in q_lower for word in topic_words):
                result.extend(facts)
            # Also check if query contains the full topic phrase
            elif topic_lower in q_lower:
                result.extend(facts)
            # Check if any fact contains query keywords (for longer queries)
            elif any(word in fact.lower() for fact in facts for word in q_lower.split() if len(word) > 3):
                result.extend(facts)

        # If no results found in knowledge base, use Groq LLM
        if not result:
            if self.groq_client:
                try:
                    print(f"[ResearchAgent] No results in knowledge base, querying Groq LLM for: {query}")
                    # Use Groq LLM to answer the query
                    llm_response = self._query_groq(query)
                    if llm_response:
                        print(f"[ResearchAgent] Groq LLM returned response")
                        # Format the LLM response as a list of facts
                        result = self._format_llm_response(llm_response)
                    else:
                        print(f"[ResearchAgent] Groq LLM returned None")
                        result = [f"Unable to retrieve information from LLM. Please try again."]
                except Exception as e:
                    import traceback
                    error_msg = f"Error querying Groq: {str(e)}\n{traceback.format_exc()}"
                    print(f"[ResearchAgent] {error_msg}")
                    result = [f"Unable to retrieve information. Error: {str(e)}"]
            else:
                print(f"[ResearchAgent] Groq client not initialized. API key: {self.groq_api_key[:10] if self.groq_api_key else 'None'}...")
                result = [f"No specific data found for '{query}' in knowledge base. Please configure Groq API key to enable LLM search."]

        return result
    
    def _query_groq(self, query):
        """Query Groq LLM for information."""
        if not self.groq_client:
            print(f"[ResearchAgent] Groq client is None, cannot query")
            return None
            
        try:
            print(f"[ResearchAgent] Sending query to Groq: {query[:50]}...")
            chat_completion = self.groq_client.chat.completions.create(
                messages=[
                    {
                        "role": "system",
                        "content": "You are a helpful research assistant. Provide accurate, concise, and well-structured information. Format your response as clear, numbered facts or bullet points when appropriate."
                    },
                    {
                        "role": "user",
                        "content": query
                    }
                ],
                model="llama-3.1-70b-versatile",  # Using Groq's fast model
                temperature=0.7,
                max_tokens=1024,
            )
            response = chat_completion.choices[0].message.content
            print(f"[ResearchAgent] Groq response received: {len(response)} characters")
            return response
        except Exception as e:
            import traceback
            error_msg = f"Groq API error: {str(e)}\n{traceback.format_exc()}"
            print(f"[ResearchAgent] {error_msg}")
            raise  # Re-raise to be caught by caller
    
    def _format_llm_response(self, response):
        """Format LLM response into a list of facts."""
        # Split response by newlines and filter out empty lines
        lines = [line.strip() for line in response.split('\n') if line.strip()]
        
        # If response is short, return as single item
        if len(lines) <= 3:
            return [response]
        
        # Otherwise, return as list of facts
        facts = []
        for line in lines:
            # Remove numbering if present (e.g., "1. ", "- ", "* ")
            line = line.lstrip('0123456789.-* ').strip()
            if line:
                facts.append(line)
        
        return facts if facts else [response]
    
    def introduce(self):
        return "I am a research agent with knowledge base and LLM support"
    