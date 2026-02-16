import streamlit as st

st.title('login form...')

Name = st.text_input('Enter your name:')
Email = st.text_input('Enter your email:')
Password = st.text_input('Enter password')

option = st.selectbox('choose language:' , ['Python' , 'Java' , 'HTML' , 'CSS'])
st.write('selected:' , option)

if st.button('Login'):
    st.write('successfully login form' ,  Name , Email , Password)