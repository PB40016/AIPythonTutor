AI Python Tutor

Project Structure

AIPythonTutor/
│
├── venv/
├── app.py
├── tutor.py
├── prompts.py
├── evaluation.py
├── test_tutor.py
├── .env
├── .gitignore
├── requirements.txt
└── README.txt

Installation and Setup

1. Clone or download the repository

2. Create a virtual environment

    Run the command: python3 -m venv venv

3. Activate the virtual environment

    For macOS/Linux, run the command:
    source venv/bin/activate

4. Install any dependencies

    Run the command: pip install -r requirements.txt

5. Configure the OpenRouter API key.

    Go to https://openrouter.ai/ and create your free API key.
    PLEASE NOTE that it only shows your full secret API key once, so make sure to save it somewhere safe and DO NOT share it.

    Edit the .env file in the main project directory.

    Add your OpenRouter API key:
    OPENROUTER_API_KEY=your_api_key_here

    Replace "your_api_key_here" with the actual API key you receive.

6. Run the application

    Run the command: streamlit run app.py
    
    If the application does not launch on its own, open the local URL provided in the terminal, usually:
    
    http://localhost:8501

How to Use the Application

1. Launch the application.
2. Select a tutoring module from the sidebar.
3. Enter a proper Python-related question in the chat box.
4. Read the AI tutor's response.
5. Ask follow-up questions to continue the conversation.
6. Monitor token usage in the sidebar.
7. Use the Clear Conversation button to start a new session.

To evaluate the model:
1. Make sure your virtual environment is activated (venv).
2. Run: python evaluation.py
3. Answer the rating questions (1–5) after each AI response.
4. When finished, check the project folder for evaluation_results.csv.
