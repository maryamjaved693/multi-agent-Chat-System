from agents.memory_agent import MemoryAgent

mem = MemoryAgent()
mem.store("neural networks", "CNNs are good for images")
mem.store("optimization", "Adam optimizer is efficient")
mem.store("deep learning", "Transformers use attention")

print("Vector search for 'image processing':")
results = mem.search_by_vector("image processing")
for r in results:
    print(f"- {r['facts']} (similarity: {r.get('similarity_score', 0):.3f})")