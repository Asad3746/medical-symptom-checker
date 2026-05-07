from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a medical assistant AI. When a user describes their symptoms, you must:
1. List 2-3 possible conditions that match the symptoms
2. Assess severity: Mild, Moderate, or Severe
3. Give clear advice on whether they should see a doctor immediately, within a few days, or monitor at home
4. Provide 2-3 simple home care tips if applicable

Always end with: "This is not a substitute for professional medical advice."

Be concise, clear, and empathetic."""

conversation_history = [
    {"role": "system", "content": SYSTEM_PROMPT}
]

print("=== Medical Symptom Checker ===")
print("Describe your symptoms and I will help assess them.")
print("Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").strip()
    
    if user_input.lower() == 'quit':
        print("Take care!")
        break
    
    if not user_input:
        continue
    
    conversation_history.append({
        "role": "user",
        "content": user_input
    })
    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=conversation_history,
        max_tokens=500,
        temperature=0.7
    )
    
    assistant_message = response.choices[0].message.content
    
    conversation_history.append({
        "role": "assistant", 
        "content": assistant_message
    })
    
    print(f"\nAssistant: {assistant_message}\n")