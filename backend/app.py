from flask import Flask, jsonify
from flask_cors import CORS
from email_handler import fetch_emails
from ai_response import generate_response

app = Flask(__name__)
CORS(app)

@app.route("/emails", methods=["GET"])
def get_emails():
    emails = fetch_emails()
    for email_data in emails:
        email_data["ai_response"] = generate_response(email_data["body"])
    # Sort urgent emails first
    emails.sort(key=lambda x: x["priority"]=="Urgent", reverse=True)
    return jsonify(emails)

if __name__ == "__main__":
    app.run(debug=True)
