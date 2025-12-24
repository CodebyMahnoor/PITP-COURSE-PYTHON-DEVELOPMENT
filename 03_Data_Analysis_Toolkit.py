# Assignment: Data Analysis Toolkit
# Course: PITP Python Programming
# Student: Mahnoor Jawaid

import pandas as pd
import numpy as np

def load_data(filename):
    """CSV file load karta hai"""
    try:
        data = pd.read_csv(filename)
        print("✅ Data successfully loaded\n")
        return data
    except FileNotFoundError:
        print("❌ File not found")
        return None

def analyze_data(data):
    """Basic data analysis"""
    print("📊 Data Info:")
    print(data.info())

    print("\n📈 Statistical Summary:")
    print(data.describe())

def main():
    filename = "data.csv"   # sample CSV file
    data = load_data(filename)

    if data is not None:
        analyze_data(data)

if __name__ == "__main__":
    main()
# End of Data_Analysis_Toolkit.py
