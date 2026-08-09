#Import the gTTS library
from gtts import gTTS

#Get user input for the text to convert to speech
text = input("Enter the text you want to convert to speech: ")

#Create a gTTS object with the input text and specify the language as English
tts = gTTS(text=text, lang='en')

#Save the audio file as "voice.mp3"
tts.save("voice.mp3")

#Print a message indicating that the audio has been saved
print("Audio has been saved.")