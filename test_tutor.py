# Names: Pia Bhunia and Sujata Regmi
from tutor import get_tutor_response

question = "Explain what a Python variable is."

answer, token_info = get_tutor_response(
    question,
    []
)

print("\nAI TUTOR RESPONSE:")
print(answer)

print("\nTOKEN INFORMATION:")
print(token_info)