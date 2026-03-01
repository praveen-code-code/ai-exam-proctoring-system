# speech_to_text.py
import whisper

# Use a smaller model for faster CPU inference
model = whisper.load_model('tiny')

def transcribe(audio_path):
    result = model.transcribe(audio_path)
    return result['text']
