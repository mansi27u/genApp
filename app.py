import streamlit as st
import pandas as pd
import numpy as np

st.title("MY FIRST STREAMLIT APP")
st.write(":streamlit: Hii Mansi")
#st.write("Hii Mansi")
st.write(":100: Hii Mansi ")
st.text("Lets start")

name=st.text_input("Enter name : " )
if st.button("greet"):
    st.success(f"Hello,{name}")

#createing charts using pandas  & Numpy
df=pd.DataFrame(np.random.randn(10,2),columns=['A','B'])
st.line_chart(df)
st.bar_chart(df)                

#Sidebar, image & videos
st.sidebar.title("Navigation")
st.image("https://picsum.photos/400")
st.video("https://www.youtube.com/watch?v=V9vuCByb6js")

#upload CSV file
upload_csv=st.file_uploader("upload a csv file",type='csv')
if upload_csv:
    df=pd.read_csv(upload_csv)
    st.dataframe(df)

#Text & Markdown Formattihng
st.header("This is A Header")
st.subheader("This is a Subheader")
st.markdown("**Bold** , *Italic*, 'Code' [Link](http://streamlit.io)")
st.code("for i in range(5): print(i)", language="python")

#Input components in streamlit
st.text_input("Whats Your Name??")
st.text_area("write something....")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("Choose a range ",0,100)
st.selectbox("Select a fruit",["Apple","Banana","Mango"])
st.multiselect("Choose toppings",["Cheese","Tomato","Olives"])
st.radio("Pick one", ["Option A", "Option B"])
st.checkbox("I Agree to the items.")