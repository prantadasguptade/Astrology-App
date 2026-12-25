import streamlit as st
import datetime
import google.genai as genai
GEMINI_API_KEY="AQ.Ab8RN6ICzgcZLFMy7QuwlEPCQkH73Z1wLN86NLimpX7Qwgpx_g"
client = genai.Client(api_key= GEMINI_API_KEY)
st.title("Your Chinese Astrologer Companion")
Name = st.text_input("Enter your name: ")
st.write(f"Hello,welcome to the astro app {Name}!")
doy = st.number_input("Enter your date of year: ", min_value=1900, max_value=2026)
dob = st.date_input(
    "Enter your date of birth:",
    min_value=datetime.date(1900, 1, 1),
    max_value=datetime.date(2026, 12, 31)
)

if st.button("Get Chinese Astrological Prediction for 2027"):
    response = client.models.generate_content(
    model= "gemini-3.1-flash-lite",
    contents=  f""" you are a expert chinese astrologer, Provide a detailed astrological prediction of year 2027 in bullet points for a person born in {doy} and name is {Name}. The prediction should be under 100 words. """,
    )
    st.write(response.text)
if st.button("Get Vedic Prediction for 2027"):
    response1 = client.models.generate_content(
    model= "gemini-3.1-flash-lite",
    contents=  f""" you are a expert vedic astrologer, Provide a detailed astrological prediction of year 2027 in bullet points for a person born in {dob} and name is {Name}. The prediction should be under 100 words. """,
    )
    st.write(response1.text)

if st.button("Get both Predictions analysis for 2027"):
    response3 = client.models.generate_content(
    model= "gemini-3.1-flash-lite",
    contents=  f""" you are a expert chinese and vedic astrologer, Provide a detailed astrological prediction of year 2027 in bullet points for a person born in {doy} and {dob} and name is {Name}. The prediction should be under 200 words. """,
    )
    st.write(response3.text)



