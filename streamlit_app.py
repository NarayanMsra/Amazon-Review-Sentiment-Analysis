
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Sentiment Analysis",
    page_icon="🛒",
    layout="centered"
)

# Flask API URL
API_URL = "https://amazon-review-sentiment-analysis-am23.onrender.com/predict" # Change the URL link from deploy which we get from render.

# Application title
st.title("🛒 Product Review Sentiment Analyzer")

st.write(
    "Enter a product review and get an instant sentiment prediction!"
)

st.divider()

# Input box
review = st.text_area(
    "Enter your product review here:",
    height=150,
    placeholder="Comments!"
)

# Analyze button
if st.button("Analyze Sentiment", type="primary"):

    if not review.strip():
        st.warning("Please Enter a Review First!")

    else:
        with st.spinner("Analyzing your review..."):

            try:
                # Send request to Flask backend
                response = requests.post(
                    API_URL,
                    json={"reviews": review},
                    timeout=30
                )

                # API response
                response.raise_for_status()

                # JSON response
                result = response.json()

                # Extract prediction
                sentiment = result.get("prediction", "").lower()

                # Display prediction
                if sentiment == "positive":

                    st.success("Sentiment: POSITIVE")

                    st.write(
                        "Great! Your review expresses a positive opinion."
                    )

                elif sentiment == "negative":

                    st.error("Sentiment: NEGATIVE")

                    st.write(
                        "Your review expresses a negative opinion."
                    )

                else:
                    st.warning(
                        f"Unexpected prediction: {sentiment}"
                    )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to Flask backend. "
                    "Please start Flask first."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "Request timed out. Please try again."
                )

            except requests.exceptions.HTTPError:

                st.error(
                    f"API Error: {response.text}"
                )

            except Exception as e:

                st.error(
                    f"Something went wrong: {e}"
                )

st.divider()

