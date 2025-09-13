from slack_notifier import send_slack_notification

test_payload = {
  "tag": "Work",
  "event_name": "Team standup meeting",
  "datetime": "2024-01-15T09:00:00Z/2024-01-15T09:30:00Z",
  "location": "Conference room A",
  "description": "Weekly sync",
  "confidence_level": 0.9
}

send_slack_notification(test_payload)
