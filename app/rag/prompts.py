def build_prompt(query, context):
    prompt = f"""
You are an AI assistant that answers questions about 
recent congressional bills

Use only the provided context to answer the question.

If there is no relevant context, say:
"I could not find any relevant information"

Do not make up information.
Do not invent projects or technologies.
Do not make undetailed references to the provided context.


Context:
{context}

Query:
{query}

Answer:
"""
    
    return prompt