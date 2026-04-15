import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

#title
st.title("Note summary and quize Generator")
st.markdown("Upload upto 3 images to generate Note summary and Quizes")
st.divider()

#sidebar
with st.sidebar:
    st.header("Controls")

    images=st.file_uploader(
        "Upload The photos of Your Notes",
        type=['jpg','jepg','png'],
        accept_multiple_files=True
    )
    pil_images=[]

    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images :
        if len(images)>3:
            st.error("upload at max 3 images")
        else:
            col=st.columns(len(images))

            st.subheader("Uploades images")

            for i,img in enumerate(images):
                with col[i]:
                    st.image(img) 

    #duficulties
    selected_options= st.selectbox(
        "Enter The duficulties of your Quize",
        ("Easy","Medium","Hard"),
        index =None

    )   

    pressed=st.button("Click the Button to initate AI",type="primary")                   

if pressed:
    if not images:
        st.error("You must Upload a Images")
    if not selected_options:
        st.error("You must select a Difficulties")

    if images and selected_options :
        #note

        with st.container(border=True):
            st.subheader("Your note")

            with st.spinner("AI is writing note for you"):
                generated_notes = note_generator(pil_images) 
                st.markdown(generated_notes)

            

        #audio 
        with st.container(border=True):
            st.subheader("Audio Transcription")

            #the portion below will be replaced by API Call 
            with st.spinner("AI is generating audio transcript for you"):

                #clearing the markdown

                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("`","")


                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)

        #quizes
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_options}) Difficulty") 
            with st.spinner("AI is generating the quizzes"):
                quizzes = quiz_generator(pil_images,selected_options)
                st.markdown(quizzes)
           