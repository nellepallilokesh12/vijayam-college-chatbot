import json
import urllib.request
import urllib.error

MODEL = "llama3.2:1b"

print("=" * 45)
print("AI COLLEGE ENQUIRY CHATBOT")
print("=" * 45)

print("Welcome! Ask me your college questions.")
print("Type 'exit' to close the chatbot.")

# College information for the AI
college_info = """
College: Vijayam Institute of Technology
Location: Chittoor

IMPORTANT:
Only use the college information provided here.
If information is missing, tell the student to
contact the college office.
Never invent course details, fees or admission dates.
"""

while True:
    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Chatbot: Thank you! Have a nice day.")
        break

    if not question:
        print("Chatbot: Please enter a question.")
        continue

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful College Enquiry Assistant. "
                "Answer in simple English. Use this information:\n"
                + college_info
            )
        },
        {
            "role": "user",
            "content": question
        }
    ]

    data = json.dumps({
        "model": MODEL,
        "messages": messages,
        "stream": False
    }).encode("utf-8")

    request = urllib.request.Request(
        "http://localhost:11434/api/chat",
        data=data,
        headers={"Content-Type": "application/json"}
    )

    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))

        answer = result["message"]["content"]
        print("\nChatbot:", answer)

    except urllib.error.URLError as error:
        print("Could not connect to Ollama.")
        print("Please check whether Ollama is running.")
        print("Details:", error)

    except Exception as error:
        print("Something went wrong:", error)

