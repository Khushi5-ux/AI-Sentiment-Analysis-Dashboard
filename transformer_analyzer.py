from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)

def analyze_transformer(review):
    result = classifier(review)[0]

    label = result["label"].capitalize()
    confidence = result["score"]

    return confidence, label