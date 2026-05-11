import streamlit as st
import math

st.title("Scientific Calculator Chatbot")

user_input = st.text_input("Enter Calculation")

def calculate(expression):

    try:
        expression = expression.replace("sin", "math.sin")
        expression = expression.replace("cos", "math.cos")
        expression = expression.replace("tan", "math.tan")
        expression = expression.replace("sqrt", "math.sqrt")
        expression = expression.replace("log", "math.log10")

        result = eval(expression)

        return result

    except:
        return "Invalid Expression"

if st.button("Calculate"):

    answer = calculate(user_input)

    st.success(f"Result: {answer}")
