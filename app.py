import streamlit as st
import pandas as pd
import re

# --- CONFIGURATION ---
# Define points for 1st, 2nd, 3rd place per Match ID
# (Based on your previous document)
# --- CONFIGURATION ---
# Google Sheet Details
SHEET_ID = "1TVOzmUtwOiyjG2N1mVy3NUQibQDAuNXhK8GyiMKomrM"
SHEET_GID = "855304327"  # Leaderboard Tab
CSV_EXPORT_URL = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/export?format=csv&gid={SHEET_GID}"

# --- MAIN APP ---
st.title("🤖 Robotics Competition Live Scores")

# 1. LOAD DATA
try:
    # Load directly from Google Sheets
    df = pd.read_csv(CSV_EXPORT_URL)
    
    # 2. DISPLAY LEADERBOARD
    st.subheader("🏆 Current Standings")
    st.dataframe(df, use_container_width=True)
    
except Exception as e:
    st.error(f"Could not load data from Google Sheets. Error: {e}")
    st.info("Check if the spreadsheet is public or if the GID is correct.")