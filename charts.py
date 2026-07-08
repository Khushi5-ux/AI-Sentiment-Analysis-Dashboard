import matplotlib.pyplot as plt

def sentiment_pie_chart(positive, neutral, negative):
    labels = ["Positive", "Neutral", "Negative"]
    values = [positive, neutral, negative]

    fig, ax = plt.subplots(figsize=(5,5))

    ax.pie(
        values,
        labels=labels,
        autopct="%1.1f%%",
        startangle=90
    )

    ax.set_title("Sentiment Distribution")

    return fig

import matplotlib.pyplot as plt

def sentiment_bar_chart(positive, neutral, negative):

    labels = ["Positive", "Neutral", "Negative"]
    values = [positive, neutral, negative]

    fig, ax = plt.subplots(figsize=(5,3.5))

    ax.bar(labels, values)
    ax.axhline(0, color="black", linewidth=1)

    ax.set_title("Sentiment Count")
    ax.set_ylabel("Number of Reviews")

    return fig



from wordcloud import WordCloud

def generate_wordcloud(text):

    wordcloud = WordCloud(
        width=500,
        height=200,
        background_color="white"
    ).generate(text)

    fig, ax = plt.subplots(figsize=(5, 2.5))

    ax.imshow(wordcloud, interpolation="bilinear")
    ax.axis("off")

    return fig

def confidence_chart(df):

    fig, ax = plt.subplots(figsize=(8,3.5))

    colors = []
    for score in df["Score"]:
        if score > 0:
            colors.append("green")
        elif score < 0:
            colors.append("red")
        else:
            colors.append("gray")

    ax.bar(range(len(df)), df["Score"], color=colors)

    ax.set_title("Confidence Score per Review")
    ax.set_xlabel("Review Number")
    ax.set_ylabel("Score")

    return fig
