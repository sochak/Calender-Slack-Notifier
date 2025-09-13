from flask import Flask, request, jsonify
from categorizer import categorize_event
from slack_notifier import send_slack_notification

app = Flask(__name__)

@app.route("/calendar-webhook", methods=["POST"])
def calendar_webhook():
    event = request.json

    tag, confidence = categorize_event(event["summary"], event.get("description", ""))

    payload = {
        "tag": tag,
        "event_name": event["summary"],
        "datetime": f"{event['start']}/{event['end']}",
        "location": event.get("location", ""),
        "description": event.get("description", ""),
        "confidence_level": confidence
    }

    send_slack_notification(payload)
    return jsonify({"status": "ok"}), 200

if __name__ == "__main__":
    app.run(port=5000)
