import streamlit as st
from google import genai
from dotenv import load_dotenv
from PIL import Image
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

st.title("♻️ Smart Waste Classifier")

uploaded_file = st.file_uploader(
    "Upload Waste Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Image",
        use_container_width=True
    )

    with st.spinner("Analyzing Waste..."):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                image,
                """
                Analyze this waste image and provide:

                1. Waste Category
                2. Item Name
                3. Recyclable or Not
                4. Confidence Percentage
                5. Recycling Instructions
                6. Environmental Impact

                Format clearly.
                """
            ]
        )

    st.success("Analysis Complete")

    st.write(response.text)