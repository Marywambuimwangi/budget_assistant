import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from a .env file if it exists
load_dotenv()

# Initialize the OpenAI client with the API key from environment variables
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("❌ Error: OPENAI_API_KEY not found in environment variables.")
    print("Please set up a .env file with your API key.")
    exit(1)

client = OpenAI(api_key=api_key)

print("💡 AI Budgeting Assistant (Kenya Edition)")
print("------------------------------------------")

budget = input("Enter your weekly budget (Ksh): ")
goal = input("What is your financial goal? (e.g., save, eat healthy): ")

prompt = f"""
You are a financial assistant for a student in Kenya.

They have a weekly budget of Ksh {budget}.
Their goal is: {goal}.

Give:
1. A simple meal plan
2. A shopping list
3. Saving tips

Keep it practical and affordable in Kenya.
"""

response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "user", "content": prompt}
    ]
)

print("\n📊 Your Budget Plan:\n")
print(response.choices[0].message.content)
