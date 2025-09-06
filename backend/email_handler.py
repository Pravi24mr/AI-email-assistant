import pandas as pd
from utils import get_priority, get_sentiment

CSV_FILE = "emails.csv"  # make sure your file is named correctly

def fetch_emails():
    # Read CSV instead of Excel
    df = pd.read_csv(CSV_FILE)

    # Filter support-related subjects
    df = df[df['subject'].str.contains("support|query|request|help", case=False, na=False)]

    emails = []
    for _, row in df.iterrows():
        email_data = {
            "sender": row['sender'],
            "subject": row['subject'],
            "body": row['body'],
            "date": row['sent_date'],  # use sent_date column from CSV
            "priority": get_priority(row['body']),
            "sentiment": get_sentiment(row['body'])
        }
        emails.append(email_data)

    return emails
