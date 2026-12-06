# Names: Pia Bhunia and Sujata Regmi
import csv
import tiktoken
from tutor import get_tutor_response

# Five evaluation test cases
test_cases = [
    {
        "module": "Concept Explainer",
        "question": "Explain what a Python for loop is. Give a simple example."
    },
    {
        "module": "Code Example Generator",
        "question": "Show me a Python function that calculates the area of a rectangle. Explain the code."
    },
    {
        "module": "Error Debugger",
        "question": "Find and explain the error in this code: print('Hello World'"
    },
    {
        "module": "Exercise Creator",
        "question": "Create a beginner Python exercise about while loops. Include instructions but do not give me the answer."
    },
    {
        "module": "Feedback Provider",
        "question": "Evaluate my solution to add two numbers: def add(a, b): return a - b"
    }
]

# Tokenizer for approximate token analysis.
encoding = tiktoken.get_encoding("cl100k_base")


def ask_rating(label):
    # Keep asking until the user enters a whole number from 1 to 5
    while True:
        value = input(f"{label} (1-5): ").strip()
        if value in ["1", "2", "3", "4", "5"]:
            return int(value)
        print("Please type a whole number from 1 to 5.")

results = []

print("AI PYTHON TUTOR - PERFORMANCE EVALUATION")
print("=" * 50)

for test in test_cases:

    module = test["module"]
    question = test["question"]

    print(f"\nMODULE: {module}")
    print("-" * 50)
    print("Question:", question)

    full_prompt = (
        f"Selected tutoring mode: {module}\n"
        f"Student request: {question}"
    )

    try:
        answer, token_info = get_tutor_response(
            full_prompt,
            []
        )

        print("\nAI TUTOR RESPONSE:")
        print(answer)

        # Approximate token counts using tiktoken
        estimated_input = len(encoding.encode(full_prompt))
        estimated_output = len(encoding.encode(answer))

        # Token counts reported by the API
        api_input = token_info.get("input_tokens")
        api_output = token_info.get("output_tokens")
        api_total = token_info.get("total_tokens")

        print("\nTOKEN INFORMATION:")
        print("Estimated input tokens:", estimated_input)
        print("Estimated output tokens:", estimated_output)
        print("API-reported total tokens:", api_total)

        # Asking the evaluator to rate the responses
        print("\nRATE THIS RESPONSE FROM 1 TO 5")
        accuracy = ask_rating("Correctness")
        clarity = ask_rating("Clarity")
        usefulness = ask_rating("Educational usefulness")
        results.append({
            
            "module": module,
            "estimated_input_tokens": estimated_input,
            "estimated_output_tokens": estimated_output,
            "api_input_tokens": api_input,
            "api_output_tokens": api_output,
            "api_total_tokens": api_total,
            "correctness": accuracy,
            "clarity": clarity,
            "educational_usefulness": usefulness
        })

    except Exception as e:
        print("Evaluation error:", e)

# Save evaluation results
if results:
    with open("evaluation_results.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nEVALUATION SUMMARY")
    print("=" * 50)

    average_accuracy = sum(r["correctness"] for r in results) / len(results)
    average_clarity = sum(r["clarity"] for r in results) / len(results)
    average_usefulness = sum(r["educational_usefulness"] for r in results) / len(results)

    print(f"Responses evaluated: {len(results)}")
    print(f"Average correctness: {average_accuracy:.2f}/5")
    print(f"Average clarity: {average_clarity:.2f}/5")
    print(f"Average educational usefulness: {average_usefulness:.2f}/5")

    print("\nResults saved to evaluation_results.csv")
else:
    print("\nNo evaluation results were collected.")