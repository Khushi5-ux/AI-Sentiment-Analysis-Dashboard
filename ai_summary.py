import os
import streamlit as st

from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

@st.cache_data
def generate_summary(reviews):

    prompt = f"""
You are a senior Product Analyst.

Analyze these customer reviews:

{reviews}

Return your answer in Markdown.

Include these sections:

## Overall Sentiment

## Positive Highlights

## Negative Highlights

## Recommendations

Keep the answer under 200 words.
"""
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content