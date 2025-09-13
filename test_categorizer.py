"""
from categorizer import categorize_event

tests = [
    ("Morning run", "5k run in the park"),
    ("Team meeting", "Discuss roadmap"),
    ("Nap time", "Short rest"),
    ("Study session", "Deep work on paper")
]

for title, desc in tests:
    tag, confidence = categorize_event(title, desc)
    print(f"{title}: {tag} ({confidence})")
"""


from categorizer import categorize_event

# Example events to test
events = [
    {"title": "Team standup meeting", "description": "Daily sync with the team"},
    {"title": "Study session", "description": "Focus on research paper"},
    {"title": "Gym workout", "description": "Leg day at the gym"},
    {"title": "Short nap", "description": "Take a 30 minute break"},
    {"title": "Project planning", "description": "Plan Q2 roadmap with team"}
]

for event in events:
    tag, confidence = categorize_event(event["title"], event["description"])
    print(f"Event: {event['title']}")
    print(f"Description: {event['description']}")
    print(f"Predicted Tag: {tag} ({confidence:.2f})\n")
