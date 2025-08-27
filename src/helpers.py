

import os
import sys
import pandas as pd
from dotenv import load_dotenv

# Defensive import for Gemini SDK
try:
    import google.generativeai as genai
except ModuleNotFoundError:
    print("❌ google-generativeai not found. Run 'pip install google-generativeai'")
    sys.exit(1)

# Load environment variables
load_dotenv()
api_key = os.getenv("LLM_API_KEY")
if not api_key:
    raise ValueError("Missing LLM_API_KEY in environment variables.")

# Configure Gemini
genai.configure(api_key=api_key)
model = genai.GenerativeModel("gemini-pro")

def polish_response(text: str) -> str:
    try:
        prompt = f"Rewrite this property description to sound natural and friendly:\n{text}"
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        print(f"⚠️ Gemini API error: {e}")
        return text

def format_property_response(row) -> str:
    try:
        return (
            f"{row['property_name']} — {row['bedrooms']} BHK ({row['area_sqft']} sqft) in {row['city']}.\n"
            f"Price: {row['price']} {row['price_currency']}. Status: {row['availability']}.\n"
            f"Short: {row['short_description']} Contact: {row['agent_email']}"
        )
    except KeyError as e:
        return f"⚠️ Missing field: {e}"

def load_properties(filepath="data/properties.csv") -> pd.DataFrame:
    try:
        df = pd.read_csv(filepath)
        df.columns = df.columns.str.strip()  # Normalize column names
        required = ["listing_id", "property_name", "city", "area_sqft", "bedrooms", "bathrooms",
                    "price", "price_currency", "availability", "short_description", "agent_email"]
        missing = [col for col in required if col not in df.columns]
        if missing:
            print(f"❌ Missing columns: {missing}")
            return pd.DataFrame()
        return df
    except Exception as e:
        print(f"❌ Error loading CSV: {e}")
        return pd.DataFrame()

def get_property_by_id(df, listing_id: str):
    if "listing_id" not in df.columns:
        return pd.DataFrame()
    return df[df["listing_id"].str.upper() == listing_id.upper()]

def get_property_by_name(df, name: str):
    if "property_name" not in df.columns:
        return pd.DataFrame()
    return df[df["property_name"].str.lower().str.contains(name.lower())]

FAQS = {
    "office": "Our office is located at 101 Zorever Tower, Bangalore.",
    "hours": "We operate Monday to Saturday, 9 AM to 6 PM IST.",
    "contact": "You can reach us at support@zorever.com or call +91-9876543210."
}

def save_booking(name, phone, listing_id, property_name, user_message):
    filename = "data/visits.csv"
    file_exists = os.path.isfile(filename)
    with open(filename, mode='a', newline='', encoding='utf-8') as file:
        import csv
        from datetime import datetime
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["timestamp", "listing_id", "property_name", "name", "phone", "user_message"])
        writer.writerow([
            datetime.now().isoformat(),
            listing_id or "",
            property_name or "",
            name,
            phone,
            user_message
        ])
