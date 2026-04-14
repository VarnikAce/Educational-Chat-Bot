# ZERO-SHOT PROMPT
def zero_shot_prompt(question):
    return question


# FEW-SHOT PROMPT (Education examples)
def few_shot_prompt(question):
    examples = """
    Q: What is photosynthesis?
    A: Photosynthesis is the process by which plants convert sunlight into energy.

    Q: What is Newton's First Law?
    A: An object remains at rest or in motion unless acted upon by an external force.

    Q: Solve: 2 + 2
    A: 4
    """
    return examples + "\nQ: " + question


# CHAIN-OF-THOUGHT PROMPT
def cot_prompt(question):
    return f"""
    Answer the following question step by step in a clear educational way.

    Question: {question}
    """