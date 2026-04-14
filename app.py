
import streamlit as st
import requests

# ===============================
# Helper: Generate Risk Summary
# ===============================
def generate_risk_summary(text):
    lines = [l.strip() for l in text.split("\n") if len(l.strip()) > 30]

    if len(lines) < 3:
        return "Not enough data to generate risk assessment."

    total = len(lines)

    political = lines[: total // 3]
    conflict = lines[total // 3 : 2 * total // 3]
    economic = lines[2 * total // 3 :]

    summary = "### 🏛️ Political Risk\n"
    for l in political:
        summary += f"- {l}\n"

    summary += "\n### ⚔️ Conflict & Violence Risk\n"
    for l in conflict:
        summary += f"- {l}\n"

    summary += "\n### 💰 Economic Risk\n"
    for l in economic:
        summary += f"- {l}\n"

    return summary


# ===============================
# Streamlit UI
# ===============================
st.title("Country Risk Assessment")

country = st.text_input("Enter Country Name")

if st.button("Generate Risk Assessment"):

    if not country:
        st.warning("Please enter a country name.")

    else:
        st.info(f"Fetching live news for {country}...")

        
        import os
        SERP_API_KEY = os.getenv("SERP_API_KEY")


        url = "https://serpapi.com/search.json"

        params = {
            "engine": "google",
            "q": f"{country} political conflict economic risk",
            "tbm": "nws",
            "api_key": SERP_API_KEY,
            "num": 8
        }

        try:
            response = requests.get(url, params=params, timeout=10)
            data = response.json()

            if "error" in data:
                st.error(f"SERP Error: {data['error']}")

            else:
                results = []

                # SERP may return data in different keys
                if "top_stories" in data:
                    results = data["top_stories"]
                elif "news_results" in data:
                    results = data["news_results"]
                elif "organic_results" in data:
                    results = data["organic_results"]

                if not results:
                    st.error("No news data received from SERP.")

                else:
                    combined_text = ""

                    for item in results:
                        title = item.get("title", "")
                        snippet = item.get("snippet", "")
                        combined_text += f"{title}\n{snippet}\n\n"

                    risk_summary = generate_risk_summary(combined_text)

                    st.subheader("Risk Assessment Summary")
                    st.markdown(risk_summary)

        except Exception as e:
            st.error(f"Error fetching news: {e}")
