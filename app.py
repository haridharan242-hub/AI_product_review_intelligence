import streamlit as st
import pandas as pd
from textblob import TextBlob

# Title
st.title("AI Product Review Intelligence")

st.write("Analyze multiple customer reviews using sentiment analysis.")

# Product information
st.subheader("Product Information")

product_name = st.text_input("Enter Product Name:")

# Reviews
st.subheader("Enter Product Reviews")

reviews_text = st.text_area(
    "Enter one review per line:",
    height=200
)

# Analyze button
if st.button("Analyze Reviews"):

    if reviews_text.strip():

        reviews = reviews_text.split("\n")

        results = []

        # Product aspects
        aspects = {
            "Battery": ["battery", "charging", "charge"],
            "Camera": ["camera", "photo", "picture"],
            "Performance": ["performance", "speed", "fast", "slow"],
            "Price": ["price", "cost", "expensive", "cheap"],
            "Quality": ["quality", "durable", "build"],
            "Display": ["display", "screen"]
        }

        # Analyze each review
        for review in reviews:

            if review.strip():

                analysis = TextBlob(review)

                polarity = analysis.sentiment.polarity

                # Determine sentiment
                if polarity > 0:
                    sentiment = "Positive 😊"

                elif polarity < 0:
                    sentiment = "Negative 😞"

                else:
                    sentiment = "Neutral 😐"

                # Find product aspects
                review_lower = review.lower()

                detected_aspects = []

                for aspect, keywords in aspects.items():

                    if any(
                        keyword in review_lower
                        for keyword in keywords
                    ):
                        detected_aspects.append(aspect)

                # If no aspect is found
                if not detected_aspects:
                    detected_aspects.append("General")

                # Save result
                results.append({
                    "Review": review,
                    "Aspect": ", ".join(detected_aspects),
                    "Sentiment": sentiment,
                    "Score": round(polarity, 2)
                })

        # Create DataFrame
        df = pd.DataFrame(results)

        # Product name
        st.subheader("Product")

        if product_name.strip():
            st.write(product_name)
        else:
            st.write("Product name not provided")

        # Review summary
        st.subheader("Review Summary")

        total_reviews = len(df)

        positive_reviews = (
            df["Sentiment"] == "Positive 😊"
        ).sum()

        negative_reviews = (
            df["Sentiment"] == "Negative 😞"
        ).sum()

        neutral_reviews = (
            df["Sentiment"] == "Neutral 😐"
        ).sum()

        st.write("Total Reviews:", total_reviews)

        st.write("Positive Reviews:", positive_reviews)

        st.write("Negative Reviews:", negative_reviews)

        st.write("Neutral Reviews:", neutral_reviews)

        # Overall sentiment
        sentiment_score = df["Score"].mean()

        st.subheader("Overall Product Sentiment")

        if sentiment_score > 0:
            st.success("Overall Sentiment: Positive 😊")

        elif sentiment_score < 0:
            st.error("Overall Sentiment: Negative 😞")

        else:
            st.info("Overall Sentiment: Neutral 😐")

        # Success message
        st.success("Reviews analyzed successfully!")

        # Analysis results
        st.subheader("Analysis Results")

        st.dataframe(df)

        # Sentiment distribution
        st.subheader("Sentiment Distribution")

        sentiment_counts = df["Sentiment"].value_counts()

        st.bar_chart(sentiment_counts)

        # Product aspect distribution
        st.subheader("Product Aspect Distribution")

        aspect_counts = {}

        for aspect_list in df["Aspect"]:

            for aspect in aspect_list.split(", "):

                aspect_counts[aspect] = (
                    aspect_counts.get(aspect, 0) + 1
                )

        st.bar_chart(aspect_counts)

    else:

        st.warning("Please enter at least one review.")