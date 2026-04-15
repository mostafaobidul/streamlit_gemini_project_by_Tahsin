from google import genai
from dotenv import load_dotenv
import os ,io
from gtts import gTTS

#load the environment
load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")

#initialize client
client = genai.Client(api_key=api_key)


#note genrator
def note_generator(images):

    prompt="""Summary the picture in note format as max 100 words
    make sure to add necessary markdown to diffreariate different section
"""

    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[images,prompt]
    )

    return response.text

##for audio
def audio_transcription(text):
    speech = gTTS(text,lang='bn',slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer






#for quize
def quiz_generator(image,difficulty):

    prompt = f"Generate 3 quizzes based on the {difficulty}. Make sure to add markdown to differentiate the options. Add correct answer too,after the quiz"


    response = client.models.generate_content(
        model = "gemini-3-flash-preview",
        contents=[image,prompt]
    )

    return response.text 