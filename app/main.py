from dotenv import load_dotenv
load_dotenv()
from rag.generator import generate_response
from rag.retriever import retriever
from rag.prompts import build_prompt

def main():
    print("AI Agent ready. Type 'exit' to quit.\n")

    while True:
        query = input("> ")
        if query.lower() in ["exit", "quit"]:
            break

        context = retriever(query)
        prompt = build_prompt(query, context)
        response = generate_response(prompt)

        print("\nAgent:", response, "\n")

if __name__ == "__main__":
    main()