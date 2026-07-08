import streamlit as st
import pandas as pd


from analyzer import analyze_sentiment
from transformer_analyzer import analyze_transformer
from ai_summary import generate_summary
from charts import sentiment_pie_chart
from charts import (
    sentiment_pie_chart,
    sentiment_bar_chart,
    generate_wordcloud,
    confidence_chart
)

st.set_page_config(
    page_title="AI Sentiment Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sentiment Analysis Dashboard")
st.caption(
    "Analyze customer reviews using VADER or RoBERTa, visualize sentiment trends, and generate AI-powered customer insights."
)

col1, col2 = st.columns([1, 2])

with col1:
    model_choice = st.selectbox(
        "Choose Sentiment Model",
        [
            "VADER",
            "RoBERTa Transformer",
            "Compare Both Models"
        ]
    )

with col2:
    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"]
    )

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
else:
    df = pd.read_csv("data/reviews.csv")

if "review" not in df.columns:
    st.error("❌ The CSV must contain a column named 'review'.")
    st.stop()

scores = []
sentiments = []

for review in df["review"]:

    if model_choice == "VADER":
        score, sentiment = analyze_sentiment(review)

    else:
        
        score, sentiment = analyze_transformer(review)

        # Convert labels to match our dashboard
     

    scores.append(score)
    sentiments.append(sentiment)

df["Score"] = scores
df["Sentiment"] = sentiments

if model_choice == "Compare Both Models":

    vader_scores = []
    vader_sentiments = []

    roberta_scores = []
    roberta_sentiments = []

    for review in df["review"]:

        v_score, v_sentiment = analyze_sentiment(review)
        r_score, r_sentiment = analyze_transformer(review)

        vader_scores.append(v_score)
        vader_sentiments.append(v_sentiment)

        roberta_scores.append(r_score)
        roberta_sentiments.append(r_sentiment)

    compare_df = pd.DataFrame({
        "Review": df["review"],
        "VADER": vader_sentiments,
        "RoBERTa": roberta_sentiments
    })

    compare_df["Agreement"] = (
        compare_df["VADER"] == compare_df["RoBERTa"]
    )

    agreement = compare_df["Agreement"].mean() * 100


reviews_text = "\n".join(df["review"])

with st.spinner("🤖 Generating AI Insights..."):
    summary = generate_summary(reviews_text)

positive = (df["Sentiment"] == "Positive").sum()
negative = (df["Sentiment"] == "Negative").sum()
neutral = (df["Sentiment"] == "Neutral").sum()

st.header("📈 Dashboard Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("😊 Positive", positive)

with col2:
    st.metric("😐 Neutral", neutral)

with col3:
    st.metric("☹️ Negative", negative)

    st.divider()

    import matplotlib.pyplot as plt

st.header("📊 Visual Analytics")

left, right = st.columns(2)

with left:

    st.subheader("Pie Chart")

    fig = sentiment_pie_chart(
        positive,
        neutral,
        negative
    )

    st.pyplot(fig)

with right:

    st.subheader("Bar Chart")

    bar_fig = sentiment_bar_chart(
        positive,
        neutral,
        negative
    )

    st.pyplot(bar_fig)
    st.divider()

st.header("☁️ Most Frequent Words")

wordcloud_fig = generate_wordcloud(reviews_text)

st.pyplot(wordcloud_fig)

st.header("📈 Confidence Scores")

confidence_fig = confidence_chart(df)

st.pyplot(confidence_fig)
st.divider()

# -------AI Customer Insights-------

st.header("🤖 AI Customer Insights")

with st.container(border=True):
    st.markdown(summary)


if model_choice == "Compare Both Models":

    st.header("🤝 Model Comparison")

    st.metric(
        "Agreement Rate",
        f"{agreement:.1f}%"
    )

    st.dataframe(compare_df)


# ---------- Reviews ----------

st.header("📝 Customer Reviews")
st.subheader("🎯 Filter Reviews")

selected_sentiment = st.selectbox(
    "Choose Sentiment",
    ["All", "Positive", "Neutral", "Negative"]
)

if selected_sentiment == "All":
    filtered_df = df
else:
    filtered_df = df[df["Sentiment"] == selected_sentiment]


st.subheader("🔍 Search Reviews")

search = st.text_input("Enter a keyword")

if search:
    filtered_df = filtered_df[
        filtered_df["review"].str.contains(search, case=False)
    ]

st.dataframe(
    filtered_df,
    use_container_width=True
)


csv = filtered_df.to_csv(index=False).encode("utf-8")

st.header("📥 Export Results")

st.caption("Download the filtered sentiment analysis as a CSV file.")
st.download_button(
    label="📥 Download Results",
    data=csv,
    file_name="sentiment_results.csv",
    mime="text/csv"
)
st.divider()
st.caption(
    "Built using Python, Streamlit, VADER, RoBERTa and Groq"
)


