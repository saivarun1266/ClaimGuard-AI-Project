import streamlit as st
import pandas as pd
from PIL import Image
import google.generativeai as genai
from datetime import datetime
import os


# ==============================
# CONFIG
# ==============================

st.set_page_config(
    page_title="ClaimGuard AI",
    page_icon="🔍",
    layout="wide"
)


# PUT YOUR GEMINI API KEY HERE

GEMINI_API_KEY = "ADD_YOUR_API_KEY_HERE"

genai.configure(
    api_key=GEMINI_API_KEY
)


model = genai.GenerativeModel(
    "gemini-2.5-flash"
)



# ==============================
# AI AGENT FUNCTION
# ==============================


def analyze_claim(image, claim, history):


    prompt = f"""

You are ClaimGuard AI.

You are a multimodal evidence verification agent.

Analyze the damage claim.

Object types:
- car
- laptop
- package


Your tasks:

1. Identify object
2. Find visible damage
3. Find damaged part
4. Estimate severity
5. Compare image with user claim
6. Check user history risk
7. Decide:

SUPPORTED
CONTRADICTED
NOT ENOUGH INFORMATION


User Claim:
{claim}


User History:
{history}


Return answer in this format:


Object:

Damage:

Part:

Severity:

Decision:

Reason:


"""


    response = model.generate_content(
        [
            prompt,
            image
        ]
    )


    return response.text




# ==============================
# WEBSITE UI
# ==============================


st.title("🔍 ClaimGuard AI")
st.subheader(
"Multi Modal Evidence Review Agent"
)


st.write(
"""
Upload damage image and enter claim.
AI will verify evidence.
"""
)



col1,col2 = st.columns(2)


with col1:

    uploaded_image = st.file_uploader(
        "Upload Evidence Image",
        type=[
            "jpg",
            "png",
            "jpeg"
        ]
    )


    claim = st.text_area(
        "Enter Damage Claim"
    )


    history = st.text_area(
        "Enter User History"
    )


with col2:

    if uploaded_image:

        img = Image.open(uploaded_image)

        st.image(
            img,
            caption="Evidence Image",
            width=300
        )



# ==============================
# ANALYZE BUTTON
# ==============================


if st.button("Analyze Claim 🚀"):


    if uploaded_image and claim:


        with st.spinner(
            "AI Agent Reviewing Evidence..."
        ):


            image = Image.open(
                uploaded_image
            )


            result = analyze_claim(
                image,
                claim,
                history
            )


        st.success(
            "Analysis Complete"
        )


        st.subheader(
            "AI Decision"
        )

        st.write(result)



        # Save CSV


        data = {

            "time":[datetime.now()],

            "claim":[claim],

            "result":[result]

        }


        df = pd.DataFrame(
            data
        )


        df.to_csv(
            "output.csv",
            index=False
        )



        # Save transcript


        with open(
            "log.txt",
            "a",
            encoding="utf-8"
        ) as f:


            f.write(
                "\nUSER CLAIM:\n"
            )


            f.write(
                claim
            )


            f.write(
                "\n\nAI RESPONSE:\n"
            )


            f.write(
                result
            )


            f.write(
                "\n----------------\n"
            )



        st.success(
            "output.csv and log.txt created"
        )


    else:


        st.warning(
            "Please upload image and claim"
        )



# ==============================
# DOWNLOAD FILES
# ==============================


st.divider()


st.header(
    "Submission Files"
)


if os.path.exists(
    "output.csv"
):


    with open(
        "output.csv",
        "rb"
    ) as f:


        st.download_button(
            "Download output.csv",
            f,
            "output.csv"
        )


if os.path.exists(
    "log.txt"
):


    with open(
        "log.txt",
        "rb"
    ) as f:


        st.download_button(
            "Download log.txt",
            f,
            "log.txt"
        )
