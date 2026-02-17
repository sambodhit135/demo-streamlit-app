import streamlit as st
import pandas as pd
import numpy as np  

# st.title("Hello,streamlit!")
# st.write(":streamlit: this is your first streamlit app.")    
# st.text("Lest get starteed")

# name = st.text_input("What is your name?")
# if st.button("greet"):
#     st.success(f"Hello, {name}!")

# df = pd.DataFrame(np.random.randn(10, 2), columns=['A', 'B'])
# st.line_chart(df)
# st.bar_chart(df)

# st.sidebar.title("Navigation");
# st.image("https://www.scientificamerican.com/article/how-did-dinosaurs-see-smell-hear-and-move/",caption="Dinosaur")
# st.video("https://www.youtube.com/watch?v=QH2-TGUlwu4")

# upload_file = st.file_uploader("Upload a CSV", type='csv')
# if upload_file:
#     df = pd.read_csv(upload_file)
#     st.dataframe(df)
# st.title("Text and Markdown Demo")
# st.header("This is a header")
# st.subheader("This is a subheader")
# st.markdown("**Bold**,*Italic*,'Code',[Link](https://www.streamlit.io/)")
# st.code("for i in range(5): print(i)",language="python")

# st.text_input("What is your name?")
# st.text_area("Write Something...")
# st.number_input("Enter a number", min_value=0, max_value=100)
# st.slider("Choose a range", 0, 100)
# st.selectbox("Select a fruit", ["Apple", "Mango", "Banana"])
# st.multiselect("Choose toppings", ["Cheese", "Tomato", "Olives"])
# st.radio("Choose one", ["Option A", "Option B", "Option C"])
# st.checkbox("I agree to the terms and conditions")

# if st.button("Click me"):
#     st.success("Button Clicked!")
# if st.checkbox("Show Details"):
#     st.success("Here are More Details..")

# option = st.radio("choose  view",["Show Chart","Show table"])
# if option == "Show Chart":
#     st.write("This is a chart")
# else:
#     st.write("Table would Apper here")

with st.form("login.form"):
        username = st.text_input("username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

if submitted:
        st.success(f"Welcome,{username}")
