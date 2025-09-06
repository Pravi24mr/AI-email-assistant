from textblob import TextBlob

def get_priority(body):
    urgent_keywords = ["immediately", "urgent", "critical", "cannot access"]
    if any(word in body.lower() for word in urgent_keywords):
        return "Urgent"
    return "Not Urgent"

def get_sentiment(body):
    analysis = TextBlob(body)
    if analysis.sentiment.polarity > 0.1:
        return "Positive"
    elif analysis.sentiment.polarity < -0.1:
        return "Negative"
    else:
        return "Neutral"
