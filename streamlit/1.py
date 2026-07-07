import streamlit as st
import pandas as pd
import numpy as np

st.title("Simple DataFrame Display")

st.write("This is a simple example of displaying a DataFrame using Streamlit.")

df = pd.DataFrame({
    'Column A': np.random.randn(10),
    'Column B': np.random.randn(10)
})

st.write(df)

## create a simple line chart
st.line_chart(df)
st.write("You can run this app using the command: `streamlit run streamlit/1.py`")


chart_data = pd.DataFrame(
    np.random.randn(20, 3), columns=['a', 'b', 'c'])
st.line_chart(chart_data)

