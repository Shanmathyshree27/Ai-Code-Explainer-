
# AI Code Explainer

An AI-powered web application that explains code in
simple, beginner-friendly language.

## Features

- Supports Python, JavaScript, and Java
- Explains the purpose of code
- Describes the main steps and logic
- Identifies potential errors and risks
- Validates empty code input
- Handles code length limits
- Displays helpful API error messages

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Google Gen AI SDK
- python-dotenv

## Installation

1. Clone the repository:

   git clone YOUR_REPOSITORY_URL

2. Navigate to the project folder:

   cd ai-code-explainer

3. Create a virtual environment:

   python -m venv .venv

4. Activate the environment on Windows:

   .venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

6. Create a `.env` file and add your Gemini API key:

   GEMINI_API_KEY=your_api_key_here

7. Run the application:

   streamlit run app.py

## How It Works

The user selects a programming language and pastes
code into the input area.

The application validates the input and sends it to
the Gemini API with a structured prompt.

The AI generates an explanation containing:

- Code purpose
- Main steps
- Potential errors or risks

The application displays the explanation using
Streamlit.

## Security

The application does not execute submitted code.

Never commit your API key or `.env` file to GitHub.
