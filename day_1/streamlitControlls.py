import streamlit as st


st.title("Hellow,Streamlit !")
st.write(":streamlit: This is your first streamlit app")
st.text(" Lets get started ")

st.title("Text Input Example")

name = st.text_input("Enter your name")

st.write("Your name is:", name)

st.title("Number Input")

age = st.number_input(
    "Enter your age",
    min_value=1,
    max_value=100,
    value=18
)

st.write("Your age is:", age)



import pandas as pd

st.title("CSV File reader")

dataset = pd.read_csv("C:/Users/shiva/Downloads/Data.csv")

if dataset is not None:

    st.subheader("Dataset")
    st.dataframe(dataset)

    st.subheader("Dataset Information")
    st.write("Rows:", dataset.shape[0])
    st.write("Columns:", dataset.shape[1])



option = st.radio("Choose view", ["Show Chart", "Show Table"])

if option == "Show Chart":
    st.write("chart would appesr here")

else:
    st.write("Show Table appear here")



import streamlit as st

st.title("Login Form")

st.header("Welcome Back!")

# Username
username = st.text_input("Enter Username")

# Password
password = st.text_input("Enter Password", type="password")

# Login Button
if st.button("Login"):

    if username == "admin" and password == "12345":
        st.success("Login Successful!")
        st.write("Welcome,", username)

    else:
        st.error("Invalid Username or Password")