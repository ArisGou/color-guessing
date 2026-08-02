import streamlit as st
import numpy as np
import ColorGuessing
import Data

st.title("Color Guessing")

r = st.slider("Select Red value:", min_value=0, max_value=255, step=1)
g = st.slider("Select Green value:", min_value=0, max_value=255, step=1)
b = st.slider("Select Blue value:", min_value=0, max_value=255, step=1)

hex_color = f"#{r:02x}{g:02x}{b:02x}"

c = np.array([r,g,b])

guess = ColorGuessing.guess_color(Data.colors, c)
st.subheader(guess)


st.markdown(f"<div style='background-color: {hex_color}; padding: 50px; border-radius: 10px;border: 1px dotted gray;'></div>",unsafe_allow_html=True)
