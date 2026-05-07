# Medical Symptom Checker — LLM-Powered AI Assistant

## Overview
A conversational AI medical assistant that analyzes user-reported symptoms and provides 
possible conditions, severity assessment, and actionable health advice using large language models.

## How It Works
1. User describes their symptoms in natural language
2. LLM processes the input using a structured medical prompt
3. Returns possible conditions, severity level, and home care tips
4. Maintains conversation history for follow-up questions

## Example Output
**Input:** "I feel pain in my hip joint when I play sports"

**Output:**
- Possible conditions: Hip Bursitis, Groin Strain, Hip Flexor Tendinitis
- Severity: Moderate
- Recommendation: See a doctor within a few days
- Home care: Ice therapy, gentle stretching, rest

## Tools & Technologies
- Python
- Groq API (LLaMA 3.3 70B)
- LangChain
- python-dotenv

## Setup
1. Clone the repo
2. Install dependencies: pip install groq langchain langchain-groq python-dotenv
3. Create a .env file with your GROQ_API_KEY
4. Run: python app.py

## Disclaimer
This tool is for educational purposes only and is not a substitute for professional medical advice.
