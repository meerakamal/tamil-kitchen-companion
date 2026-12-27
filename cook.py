import os
from sarvamai import SarvamAI
from sarvamai.play import save

client = SarvamAI(api_subscription_key=os.environ["SARVAM_API_KEY"])

items = input("What is at home? ")

response = client.chat.completions(
    model="sarvam-105b-conversations",
    messages=[
        {"role": "system", "content": "You are a friendly kitchen helper. Reply in simple spoken Tamil. Suggest one dish using the items, in 2 short sentences."},
        {"role": "user", "content": items},
    ],
)
reply = response.choices[0].message.content

audio = client.text_to_speech.convert(
    text=reply,
    language_code="ta-IN",
    model="bulbul:v3",
)
save(audio, "reply.wav")
os.startfile("reply.wav")