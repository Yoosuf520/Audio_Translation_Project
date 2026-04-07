🎙️ AI Audio Translator: English to Sinhala Speech-to-Speech
A high-performance AI pipeline that transcribes English audio, translates it into natural Sinhala, and generates high-fidelity spoken output. This project leverages state-of-the-art models from OpenAI to bridge the language gap for the 15+ million Sinhala speakers in Sri Lanka.

🚀 Features
Speech-to-Text (STT): High-accuracy English transcription using OpenAI Whisper (whisper-1).

Neural Machine Translation (NMT): Context-aware translation into Sinhala using GPT-4o.

Text-to-Speech (TTS): Natural speech generation using OpenAI TTS (tts-1-hd).

Romanized Phonetic Bridge: Implemented custom "Singlish" prompting to optimize Sinhala pronunciation for Western TTS engines.

FastAPI Backend: Asynchronous API handling for efficient audio processing.

Modern UI: Responsive frontend built with Tailwind CSS.

🛠️ Tech Stack
Language: Python 3.11

Framework: FastAPI

AI Models: OpenAI Whisper, GPT-4o, OpenAI TTS-1-HD

Frontend: Jinja2 Templates, Tailwind CSS, JavaScript (Fetch API)

Environment Management: Conda / Python-dotenv

📁 Project Structure
Plaintext
.
├── app.py              # FastAPI application & AI logic
├── templates/          # HTML frontend
│   └── index.html
├── static/             # Processed audio files (excluded from Git)
├── .env                # API Keys (excluded from Git)
├── .gitignore          # Professional Git rules
└── requirements.txt    # Project dependencies
⚙️ Installation & Setup
Clone the repository:

Bash
git clone https://github.com/Yoosuf520/Audio_Translation.git
cd Audio_Translation
Set up the environment:

Bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
Configure API Keys:
Create a .env file in the root directory:

Plaintext
OPENAI_API_KEY=your_actual_key_here
Run the application:

Bash
uvicorn app:app --reload
Access the tool at http://127.0.0.1:8000

🛡️ Security & Best Practices
API Security: Used .env and .gitignore to ensure sensitive credentials are never exposed.

Modular Design: Separated the AI processing logic from the web routing for better scalability.

Clean Version Control: Maintained a lean repository by excluding virtual environments and temporary binaries.

👨‍💻 Author
Yoosuf Ahamed

Computer Science Student | Aspiring Machine Learning Engineer

Location: Sri Lanka



