import os
from fastapi import FastAPI, Request, UploadFile, File
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from openai import OpenAI
from dotenv import load_dotenv
import uvicorn

# 1. Setup Environment and Client
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

app = FastAPI()

# 2. Folder Configuration
UPLOAD_FOLDER = "static"
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
async def main_page(request: Request):
    # Pass the request as a separate argument, or explicitly as 'context'
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={"request": request}
    )

@app.post("/process-audio")
async def process_audio(file: UploadFile = File(...)):
    # 1. Save the uploaded file correctly
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())

    # 2. Whisper: Transcription (Using latest OpenAI v1.0 syntax)
    with open(file_path, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="whisper-1", 
            file=audio_file
        )

    # 3. GPT-4o: Translation to a SPECIFIC language (Sinhala)
    response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {
            "role": "system", 
            "content": (
                "You are a professional English to Sinhala translator. "
                "Translate the input into Sinhala, but provide the output in ROMANIZED (Singlish) text only. "
                "Do NOT use Sinhala script. Use phonetic English spellings so a Western AI voice can pronounce it correctly. "
                "Example: 'Python is a language' -> 'Python kiyanne bhashawak.' "
                "Output ONLY the Romanized text."
            )
        },
        {
            "role": "user", 
            "content": transcript.text
        }
    ],
    temperature=0
    )

    translated_text = response.choices[0].message.content
    
    

    # 4. OpenAI TTS: Convert translated text back to audio
    translated_audio = "translated_speech.mp3"
    output_path = os.path.join(UPLOAD_FOLDER,  translated_audio)
    
    # OpenAI TTS: Using HD model and a different voice
    speech_res = client.audio.speech.create(
        model="tts-1-hd",  # 'hd' version provides better clarity and less robotic artifacts
        voice="shimmer",   # Shimmer or Nova often handle phonetic Sinhala better than Alloy
        input=translated_text
    )
    speech_res.stream_to_file(output_path)

    # Return the data as JSON (FastAPI does this automatically with a dict)
    return {
        "original_text": transcript.text,
        "translated_text": translated_text,
        "audio_url": f"/static/{translated_audio}"
    }

if __name__ == "__main__":
    
    uvicorn.run(app, host="0.0.0.0", port=8080)