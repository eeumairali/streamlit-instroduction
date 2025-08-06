import streamlit as st

# text and heading
st.title("Part 1: Text and Heading")
st.header("This is a header")
st.subheader("This is a subheader")
st.text("This is a simple text element.")
st.markdown("This is a **markdown** text with *italic* and **bold** formatting.")
# equation
st.markdown("Here is an equation: $E=mc^2$ and fraction $\\frac{a}{b}$")


# user input widgets
x = st.button("Click me!")
st.checkbox("Check me!")
st.radio("Choose one:", ["Option 1", "Option 2", "Option 3"])
# slider
st.slider("Select a value:", 0, 100, 50)
st.selectbox("Select an option:", ["Option A", "Option B", "Option C"])

# forms 
st.text_input("Enter your name:")
st.text_area("Enter your message:")
st.number_input("Enter a number:", min_value=0, max_value=100, value=50)
st.date_input("Select a date:")
st.time_input("Select a time:")

# data frame
import pandas as pd
data = {
    "Column 1": [1, 2, 3],
    "Column 2": ["A", "B", "C"],
    "Column 3": [4.5, 5.5, 6.5]
}   
df = pd.DataFrame(data)
st.dataframe(df)

st.json({"key": "value", "another_key": [1, 2, 3]})

st.metric("Metric Title", value=123, delta=-5)


# media elements
st.image("https://via.placeholder.com/150", caption="Sample Image")
st.video("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
# file uploader
uploaded_file = st.file_uploader("Upload a file", type=["csv", "txt"])  


# slider navigation
st.sidebar.title("Navigation")
st.sidebar.radio("Go to:", ["Part 1", "Part 2", "Part 3"])
st.sidebar.button("Submit")
# progress bar
import time
progress = st.progress(0)
max = 100
min = 0
for i in range(min, max + 1):
    time.sleep(0.0001)  # Simulate some work being done
    progress.progress(i)


## plots and graphs
import numpy as np
import matplotlib.pyplot as plt
# Generate some data
x = np.linspace(0, 10, 100)
y = np.sin(x)

fig, ax = plt.subplots()
ax.plot(x, y)
st.pyplot(fig)

# interative plot
import plotly.express as px
df_plot = pd.DataFrame({
    "x": np.random.rand(100),
    "y": np.random.rand(100),
    "category": np.random.choice(["A", "B", "C"], 100)
})
fig_plot = px.scatter(df_plot, x="x", y="y", color="category", title="Interactive Scatter Plot")
st.plotly_chart(fig_plot)
