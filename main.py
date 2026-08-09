from gtts import gTTS

text = "Hello Everyone, this is Kojo's first use of the gTTS library to convert text to speech."

tts = gTTS(text=text, lang='en')

tts.save("voice.mp3")

print("Audio has been saved.")