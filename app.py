import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")
st.title("Titanic Dashboard")

df = pd.read_csv("titani_data.csv")
#st.write(df)

#print(df.info())
df['Embarked'] = df['Embarked'].fillna('Unknown')

# get unique values for embarked port
embarked_ports = list(df['Embarked'].unique())
gender = list(df['Sex'].unique())

col1, col2 = st.columns([1, 1])
selected_port = col1.selectbox(options=embarked_ports,
                               label="Select a port")
selected_gender = col2.selectbox(options=gender,
                                 label="Select a gender")