import os
from groq import Groq

class ResearchAgent:
    def __init__(self, groq_api_key=None):
        # Initialize Groq client
        self.groq_api_key = groq_api_key or os.getenv('GROQ_API_KEY')
        self.groq_client = None
        if self.groq_api_key:
            try:
                self.groq_client = Groq(api_key=self.groq_api_key)
            except Exception as e:
                print(f"Warning: Could not initialize Groq client: {e}")
        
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

        # First, search local knowledge base
        for topic, facts in self.knowledge_base.items():
            if q_lower in topic or any(q_lower in fact.lower() for fact in facts):
                result.extend(facts)

        # If no results found in knowledge base, use Groq LLM
        if not result:
            if self.groq_client:
                try:
                    # Use Groq LLM to answer the query
                    llm_response = self._query_groq(query)
                    if llm_response:
                        # Format the LLM response as a list of facts
                        result = self._format_llm_response(llm_response)
                except Exception as e:
                    print(f"Error querying Groq: {e}")
                    result = [f"Unable to retrieve information. Error: {str(e)}"]
            else:
                result = [f"No specific data found for '{query}' in knowledge base. Please configure Groq API key to enable LLM search."]

        return result
    
    def _query_groq(self, query):
        """Query Groq LLM for information."""
        try:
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
            return chat_completion.choices[0].message.content
        except Exception as e:
            print(f"Groq API error: {e}")
            return None
    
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
    