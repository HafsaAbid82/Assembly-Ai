import requests
import assemblyai as aai
headers = {"authorization": "04db76347eec4c998e64f12797870be2"}

with open("h.mp3", "rb") as f:
    response = requests.post("https://api.assemblyai.com/v2/upload", headers=headers, files={"file": f})

response.raise_for_status() 

audio_url = response.json()['upload_url']
print(f"Uploaded Audio URL: {audio_url}")
aai.settings.api_key = "04db76347eec4c998e64f12797870be2"
transcriber = aai.Transcriber()
config = aai.TranscriptionConfig(
    language_detection=True,
    language_confidence_threshold=0.0001
)
transcript = transcriber.transcribe(audio_url, config)

print("\n--- Language code detection ---")
print(f"Detected Language Code: {transcript.json_response['language_code']}")   
print(f"Language Confidence: {transcript.json_response['language_confidence']}")
print(f"Status: {transcript.status}")
if transcript.status == aai.TranscriptStatus.error:
    print(f"Error Reason: {transcript.error}")