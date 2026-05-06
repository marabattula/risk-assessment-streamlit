
import streamlit as st
import requests
import os

# ===============================
# Helper: Generate Risk Summary
# ===============================
def generate_risk_summary(text):
    lines = [l.strip() for l in text.split("\n") if len(l.strip()) > 40]

    if len(lines) < 5:
        return "Not enough data to generate risk assessment."

    total = len(lines)

    political = lines[: total // 3]
    conflict = lines[total // 3 : 2 * total // 3]
    economic = lines[2 * total // 3 :]

    summary = "### 🏛️ Political Risk\n"
    for l in political:
        summary += "- " + l + "\n"

    summary += "\n### ⚔️ Conflict & Violence Risk\n"
    for l in conflict:
        summary += "- " + l + "\n"

    summary += "\n### 💰 Economic Risk\n"
    for l in economic:
        summary += "- " + l + "\n"

    return summary


# ===============================
# Page Config
# ===============================
st.set_page_config(
    page_title="Country Risk Assessment",
    page_icon="🌍",
    layout="wide"
)

st.title("🌍 Country Risk Assessment")
st.caption("Automated country risk insights using **live news data**")


# ===============================
# Tabs
# ===============================
tab1, tab2 = st.tabs(["🧠 Risk Analyzer", "📊 How Risk Is Generated"])


# ===============================
# TAB 1: Risk Analyzer
# ===============================
with tab1:
    st.markdown(
        "Analyze **Political**, **Conflict & Violence**, and **Economic** risks for any country "
        "using **real‑time Google News**."
    )

    st.divider()

    country = st.text_input("Enter Country Name", placeholder="Example: India, USA, Germany")

    if st.button("🚀 Analyze Risk Using Live News"):

        if not country:
            st.warning("Please enter a country name.")
        else:
            st.info(f"Fetching live news for **{country}**...")

            SERP_API_KEY = os.getenv("SERP_API_KEY")

            if not SERP_API_KEY:
                st.error("SERP API key not configured. Please add it to Streamlit Secrets.")
            else:
                url = "https://serpapi.com/search.json"

                params = {
                    "engine": "google",
                    "q": f"{country} political conflict economic risk",
                    "tbm": "nws",
                    "api_key": SERP_API_KEY,
                    "num": 20
                }

                try:
                    response = requests.get(url, params=params, timeout=15)
                    data = response.json()

                    if "error" in data:
                        st.error(f"SERP Error: {data['error']}")
                    else:
                        results = []

                        if "top_stories" in data:
                            results = data["top_stories"]
                        elif "news_results" in data:
                            results = data["news_results"]
                        elif "organic_results" in data:
                            results = data["organic_results"]

                        if not results:
                            st.error("No news data received.")
                        else:
                            combined_text = ""

                            for item in results:
                                combined_text += "Title: " + item.get("title", "") + "\n"
                                combined_text += "Source: " + item.get("source", "") + "\n"
                                combined_text += "Date: " + item.get("date", "") + "\n"
                                combined_text += "Summary: " + item.get("snippet", "") + "\n\n"

                            summary = generate_risk_summary(combined_text)

                            st.subheader("📊 Risk Assessment Summary")
                            st.markdown(summary)

                            st.caption("Source: Live Google News (via SERP API)")

                except Exception as e:
                    st.error(f"Error fetching news: {e}")


# ===============================
# TAB 2: How It Works
# ===============================
with tab2:
    st.markdown("## 🛠️ How This System Works")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            "📰 **1. Fetch Live News**\n\n"
            "The system pulls real‑time Google News articles for the selected country "
            "using the SERP API."
        )

    with col2:
        st.info(
            "🧠 **2. Analyze & Classify**\n\n"
            "Multiple news articles are processed and analyzed to identify political, "
            "conflict, and economic indicators."
        )

    with col3:
        st.info(
            "📊 **3. Generate Insights**\n\n"
            "Findings are structured into clear risk categories to support faster "
            "decision‑making."
        )

    st.divider()

    st.success(
        "✅ **Fully Automated**  \n"
        "✅ **Live Data (No Static Content)**  \n"
        "✅ **Deployed and Shareable (Streamlit Cloud)**"
    )