import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns


st.set_page_config(page_title="Credit Card Approval", page_icon="💳", layout="centered")

# ========== LOAD DATA ==========
@st.cache_data
def tampilkan():
    df = pd.read_csv("credit_card_approval.csv")
    return df

df_raw = tampilkan()

st.title("💳 Credit Card Approval - Machine Learning App")

# ========== EDA SINGKAT ==========
st.subheader("1. Preview Data")
st.dataframe(df_raw.head())

st.subheader("2. Missing Values")
st.write(df_raw.isnull().sum())

st.subheader("3. Distribusi Target")
target_col = df_raw.columns[-1]  # Anggap kolom terakhir sebagai target
fig, ax = plt.subplots()
sns.countplot(x=target_col, data=df_raw, palette="coolwarm", ax=ax)
st.pyplot(fig)


