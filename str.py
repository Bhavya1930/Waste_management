import streamlit as st
import requests

st.title(" 🗑️🚮 Waste Management ♻️")
N = b"some binary image data"  # or whatever data N is supposed to represent
img_byt = N
cam=st.camera_input("Capture an img")
if cam:
    img_byt=cam.getvalue()
    st.image(img_byt,caption="asdfgh")

if img_byt:
    dict={"file":img_byt}
    res=requests.post("http://127.0.0.1:8000/predict",files=dict)
    response=res.json()
    st.write(response["Predicited_type"])

