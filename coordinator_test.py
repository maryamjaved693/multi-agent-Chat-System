from coordinator_agent import Coordinator
import time

def run_demo():
    print("="*70)
    print("MULTI-AGENT SYSTEM DEMONSTRATION")
    print("Assignment 03 - Knowledge Representation and Reasoning")
    print("="*70)
    
    coordinator = Coordinator()
    time.sleep(1)
    
    # SCENARIO 1: Simple Query
    print("\n" + "="*70)
    print("SCENARIO 1: Simple Query")
    print('Query: "What are the main types of neural networks?"')
    print("-"*70)
    response = coordinator.handle_query("What are the main types of neural networks?")
    print("Response:\n", response)
    time.sleep(1)
    
    # SCENARIO 2: Complex Query
    print("\n" + "="*70)
    print("SCENARIO 2: Complex Query")
    print('Query: "Research transformer architectures and analyze their computational efficiency"')
    print("-"*70)
    response = coordinator.handle_query("Research transformer architectures and analyze their computational efficiency")
    print("Response:\n", response)
    time.sleep(1)
    
    # SCENARIO 3: Memory Test
    print("\n" + "="*70)
    print("SCENARIO 3: Memory Test")
    print('Query: "What did we discuss about neural networks earlier?"')
    print("-"*70)
    response = coordinator.handle_query("What did we discuss about neural networks earlier?")
    print("Response:\n", response)
    time.sleep(1)
    
    # SCENARIO 4: Multi-step
    print("\n" + "="*70)
    print("SCENARIO 4: Multi-step Query")
    print('Query: "Find information about reinforcement learning and analyze the methodologies"')
    print("-"*70)
    response = coordinator.handle_query("Find information about reinforcement learning and analyze the methodologies")
    print("Response:\n", response)
    time.sleep(1)
    
    # SCENARIO 5: Collaborative
    print("\n" + "="*70)
    print("SCENARIO 5: Collaborative Query")
    print('Query: "Compare CNN and RNN and recommend which is better for image processing"')
    print("-"*70)
    response = coordinator.handle_query("Compare CNN and RNN and recommend which is better for image processing")
    print("Response:\n", response)
    
    print("\n" + "="*70)
    print("DEMONSTRATION COMPLETE")
    print("="*70)

if __name__ == "__main__":
    run_demo()