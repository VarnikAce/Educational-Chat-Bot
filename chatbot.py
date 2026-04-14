def zero_shot(question):
    if "newton" in question.lower():
        return "Newton's laws describe motion: First law (inertia), Second law (F=ma), and Third law (action-reaction)."
    elif "photosynthesis" in question.lower():
        return "Photosynthesis is the process by which plants convert sunlight into food using chlorophyll."
    else:
        return f"{question} is an important concept explained in a simple way."


def few_shot(question):
    return f"""Example-based explanation:

Example 1: Gravity pulls objects toward Earth.
Example 2: Plants use sunlight to make food (photosynthesis).

Similarly, {question} can be understood using examples and context for better clarity."""


def cot(question):
    if "newton" in question.lower():
        return """Step-by-step explanation:

Step 1: First Law – An object stays at rest or in motion unless acted upon.
Step 2: Second Law – Force equals mass times acceleration (F = ma).
Step 3: Third Law – Every action has an equal and opposite reaction.

Final Answer: Newton's laws explain how objects move and interact with forces."""
    
    return f"""Step-by-step explanation:

Step 1: Understand {question}
Step 2: Break into smaller concepts
Step 3: Explain clearly

Final Answer: {question} is explained step-by-step for better understanding."""


def run_chatbot():
    question = input("Enter your question: ")

    print("\n🔹 Zero-Shot Response:")
    print(zero_shot(question))

    print("\n🔹 Few-Shot Response:")
    print(few_shot(question))

    print("\n🔹 Chain-of-Thought Response:")
    print(cot(question))


if __name__ == "__main__":
    run_chatbot()