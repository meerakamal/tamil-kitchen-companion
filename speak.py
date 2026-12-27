import os
from sarvamai import SarvamAI
from sarvamai.play import save

client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

audio = client.text_to_speech.convert(
    text="வணக்கம்! இன்று என்ன சமைக்கலாம்?",
    language_code="ta-IN",
    model="bulbul:v3",
)

save(audio, "hello.wav")
os.startfile("hello.wav")