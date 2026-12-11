
import streamlit as st
import requests

api_key = st.secrets["PIXABAY_API_KEY"]

response = requests.get(
    "https://pixabay.com/api/",
    params={
        "key": api_key,
        "q": "apple fruit",
        "image_type": "photo",
        "per_page": 3,
        "safesearch": "true",
    },
    timeout=15,
)

print("Status:", response.status_code)

if response.ok:
    data = response.json()
    print("Images found:", len(data.get("hits", [])))
    if data.get("hits"):
        print("API is working!")
else:
    print("API error:", response.status_code, response.text)
