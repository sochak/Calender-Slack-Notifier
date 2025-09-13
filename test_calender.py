from google_calender import list_events

events = list_events()
if not events:
    print("No events found.")
else:
    for e in events:
        start = e["start"].get("dateTime", e["start"].get("date"))
        end = e["end"].get("dateTime", e["end"].get("date"))
        print(f"{e['summary']} ({start} → {end})")
