import requests
import json

SLACK_WEBHOOK_URL = "https://hooks.slack.com/services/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"

def send_slack_notification(payload):
    # Always include "text"
    slack_message = {
        "text": f"📅 New Event: {payload['event_name']} ({payload['tag']})",
        "blocks": [
            {
                "type": "section",
                "fields": [
                    {"type": "mrkdwn", "text": f"*Tag:* {payload['tag']}"},
                    {"type": "mrkdwn", "text": f"*Event:* {payload['event_name']}"},
                    {"type": "mrkdwn", "text": f"*When:* {payload['datetime']}"},
                    {"type": "mrkdwn", "text": f"*Location:* {payload['location']}"},
                    {"type": "mrkdwn", "text": f"*Description:* {payload['description']}"},
                    {"type": "mrkdwn", "text": f"*Confidence:* {payload['confidence_level']}"},
                ]
            }
        ]
    }

    headers = {"Content-Type": "application/json"}
    response = requests.post(SLACK_WEBHOOK_URL, headers=headers, data=json.dumps(slack_message))

    if response.status_code != 200:
        print(f"❌ Failed: {response.status_code}, {response.text}")
    else:
        print("✅ Slack notification sent successfully!")
