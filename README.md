# AI Budgeting Assistant (Kenya Edition) 🇰🇪

A simple, Python-based financial assistant designed for students in Kenya. It leverages the OpenAI GPT-4o-mini model to provide personalized meal plans, shopping lists, and saving tips based on a weekly budget and financial goals.

## Features
- **Personalized Planning**: Tailored advice for Kenyan students.
- **Meal Planning**: Affordable and practical meal suggestions.
- **Shopping Lists**: Budget-conscious grocery lists.
- **Saving Tips**: Actionable advice to reach financial goals.

## Prerequisites
- Python 3.x
- OpenAI API Key

## Installation
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/budget-assistant.git
   cd budget-assistant
   ```
2. Create a `.env` file in the root directory and add your OpenAI API key:
   ```env
   OPENAI_API_KEY=your_api_key_here
   ```
3. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
1. Run the application:
   ```bash
   python app.py
   ```
2. Follow the on-screen prompts to enter your weekly budget (in Ksh) and your financial goal.

## Security Note
> [!IMPORTANT]
> This project uses a `.env` file to securely store your OpenAI API key. The `.env` file is included in `.gitignore` to prevent it from being pushed to public repositories.

## License
MIT License
