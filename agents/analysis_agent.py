class AnalysisAgent:
    def __init__(self):
        # Analysis rules or heuristics can be stored here
        self.comparison_keywords = ["compare", "versus", "vs", "better", "best", "effective"]
        self.calculation_keywords = ["calculate", "compute", "sum", "total", "average"]
        
    def analyze(self, data, analysis_type="compare"):
        """
        Analyze the given data.
        data: list of items (strings) to analyze
        analysis_type: "compare", "rank", "pros_cons", "calculate"
        """
        if not data:
            return "No data provided for analysis."
        
        if analysis_type == "compare":
            return self._compare_items(data)
        elif analysis_type == "rank":
            return self._rank_items(data)
        elif analysis_type == "pros_cons":
            return self._pros_cons(data)
        elif analysis_type == "calculate":
            return self._calculate(data)
        else:
            return f"Analysis type '{analysis_type}' not supported."
    
    def _compare_items(self, items):
        """Compare multiple items and highlight differences."""
        if len(items) < 2:
            return "Need at least 2 items for comparison."
        
        result = f"Comparison of {len(items)} items:\n"
        for i, item in enumerate(items, 1):
            result += f"{i}. {item}\n"
        
        result += "\nKey observations:\n"
        if any("CNN" in item for item in items) and any("RNN" in item for item in items):
            result += "- CNNs are better for spatial data (images), RNNs for sequential data (text).\n"
        if any("Gradient Descent" in item for item in items):
            result += "- Gradient Descent is a basic optimizer, good for convex functions.\n"
        if any("Adam" in item for item in items):
            result += "- Adam adapts learning rates, works well for deep networks.\n"
        
        return result
    
    def _rank_items(self, items):
        """Rank items by some heuristic."""
        if not items:
            return "No items to rank."
        
        # Simple ranking based on keywords
        ranked = sorted(items, key=lambda x: (
            "Adam" in x,           # Adam first
            "CNN" in x,            # CNN second
            "Transformer" in x,    # Transformer third
            len(x)                 # Shorter names last
        ), reverse=True)
        
        result = "Ranking (most to least effective):\n"
        for i, item in enumerate(ranked, 1):
            result += f"{i}. {item}\n"
        
        return result
    
    def _pros_cons(self, items):
        """Generate pros and cons for each item."""
        result = "Pros and Cons Analysis:\n"
        
        for item in items:
            result += f"\n{item}:\n"
            if "CNN" in item:
                result += "  Pros: Excellent for image recognition, translation invariant.\n"
                result += "  Cons: Computationally heavy, requires large datasets.\n"
            elif "RNN" in item:
                result += "  Pros: Handles sequential data, maintains memory.\n"
                result += "  Cons: Vanishing gradient problem, slow training.\n"
            elif "Gradient Descent" in item:
                result += "  Pros: Simple, guaranteed convergence for convex functions.\n"
                result += "  Cons: Slow, can get stuck in local minima.\n"
            elif "Adam" in item:
                result += "  Pros: Adaptive learning rates, fast convergence.\n"
                result += "  Cons: More hyperparameters, memory intensive.\n"
            else:
                result += "  Pros: General purpose.\n"
                result += "  Cons: May not be specialized.\n"
        
        return result
    
    def _calculate(self, items):
        """Perform simple calculations (example: count, average word length)."""
        count = len(items)
        if items and isinstance(items[0], str):
            avg_words = sum(len(item.split()) for item in items) / count
            avg_chars = sum(len(item) for item in items) / count
            result = f"Statistical Summary:\n"
            result += f"- Count: {count} items\n"
            result += f"- Average words per item: {avg_words:.1f}\n"
            result += f"- Average characters per item: {avg_chars:.1f}\n"
        else:
            result = f"Count: {count} items\n"
        
        return result
    
    def detect_analysis_type(self, query):
        """Detect what type of analysis is needed from a query."""
        query_lower = query.lower()
        
        if any(word in query_lower for word in self.comparison_keywords):
            return "compare"
        elif any(word in query_lower for word in self.calculation_keywords):
            return "calculate"
        elif "pros" in query_lower or "cons" in query_lower or "advantage" in query_lower:
            return "pros_cons"
        elif "rank" in query_lower or "order" in query_lower or "best" in query_lower:
            return "rank"
        else:
            return "compare"  # default
    
    def introduce(self):
        return "I am the Analysis Agent. I compare, rank, and analyze data."