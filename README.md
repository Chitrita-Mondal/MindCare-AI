# MindCare AI

**MindCare AI – An Explainable, Context-Aware Student Mental Wellness Support System**

MindCare AI is a web-based student wellness support project that uses Natural Language Processing (NLP) to reflect on emotions expressed in user-submitted text and identify possible sources of student pressure.

The system provides explainable AI-generated reflections and context-aware feedback. It is designed as a supportive tool, not as a medical or psychological diagnostic system.

## Technologies Used

- Python
- Flask
- Flask-Login
- Flask-SQLAlchemy
- SQLite
- Hugging Face Transformers
- Scikit-learn
- Pandas and NumPy
- HTML, CSS and JavaScript

## Implemented Features

1. **User Authentication**
   - User registration and login
   - Password hashing
   - Session management
   - Logout functionality

2. **AI Emotion Analysis**
   - Emotion prediction from submitted text
   - Confidence information
   - Emotion-related reflection

3. **Explainable Emotional Reflection**
   - AI-generated explanations
   - Identification of relevant words in submitted text
   - Evidence-based reflection

4. **Student Pressure Context Mapping**
   - Academic workload
   - Career uncertainty
   - Personal concerns
   - Social relationships
   - Sleep and daily routine

5. **User Feedback**
   - Users can report whether the predicted emotion matches their experience.
   - Users can provide feedback on detected contexts.

6. **Web Interface**
   - Landing page
   - Registration and login pages
   - Dashboard
   - Emotion analysis page
   - Responsive layout

## Project Structure

```text
MindCare-AI/
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── database/
├── nlp/
├── routes/
├── tests/
├── static/
│   ├── css/
│   └── js/
└── templates/
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/Chitrita-Mondal/MindCare-AI.git
cd MindCare-AI
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file in the project root and add a secret key:

```text
SECRET_KEY=your-generated-secret-key
```

Generate a random key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

6. Start the application:

```bash
python app.py
```

7. Open the application in your browser:

```text
http://127.0.0.1:5000/
```

The AI model may need an internet connection to download its files on the first run.

## Running Tests

Run the automated test suite using:

```bash
python -m pytest -v
```

## Important Note

MindCare AI is an academic support project. Its AI-generated predictions and reflections are not medical diagnoses, professional mental health advice, or a replacement for qualified support.

## Current Development Status

The authentication system, NLP modules, Flask backend integration, frontend pages, and initial automated tests have been implemented.

Further development may include persistent mood tracking, personalized recommendations, and richer emotional insights.
