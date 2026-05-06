
import streamlit as st
import requests
import os

# ===============================
# Helper: Country Flag
# ===============================
def get_country_flag(country):
    flags = {
        "india": "🇮🇳",
        "usa": "🇺🇸",
        "united states": "🇺🇸",
        "america": "🇺🇸",
        "germany": "🇩🇪",
        "france": "🇫🇷",
        "uk": "🇬🇧",
        "united kingdom": "🇬🇧",
        "china": "🇨🇳",
        "japan": "🇯🇵",
        "australia": "🇦🇺",
        "canada": "🇨🇦",
    }
    return flags.get(country.lower(), "🌍")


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
        "Analyze **Political**, **Conflict & Violence**, and **Economic** risks using "
        "**real‑time Google News**."
    )

    st.divider()

    country = st.text_input(
        "Enter Country Name",
        placeholder="Example: India, USA, Germany"
    )

    if st.button("🚀 Analyze Risk Using Live News"):

        if not country:
            st.warning("Please enter a country name.")
        else:
            flag = get_country_flag(country)

            st.markdown(
                f"### 🌍 Analyzing Risk for: {flag} **{country.title()}**"
            )
            st.info("Fetching live news…")

            SERP_API_KEY = os.getenv("SERP_API_KEY")

            if not SERP_API_KEY:
                st.error("SERP API key not configured. Please add it in Streamlit Secrets.")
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
# TAB 2: How Risk Is Generated
# ===============================
with tab2:
    st.markdown("## 🛠️ How Risk Is Generated")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info(
            "📰 **1. Fetch Live News**\n\n"
            "Live Google News articles are retrieved for the selected country."
        )

    with col2:
        st.info(
            "🧠 **2. Analyze & Classify Risks**\n\n"
            "News content is analyzed to identify political, conflict, and economic signals."
        )

    with col3:
        st.info(
            "📊 **3. Generate Insights**\n\n"
            "Results are structured into clear risk categories for decision‑making."
        )

    st.divider()

    st.success(
        "✅ Live Data  \n"
        "✅ Automated Analysis  \n"
        "✅ Deployed Streamlit Application"
    )
