"""
def categorize_event(title, description):
    text = f"{title} {description}".lower()
    if any(word in text for word in ["study", "plan", "project"]):
        return "Focus", 0.9
    elif any(word in text for word in ["meeting", "call", "work"]):
        return "Work", 0.85
    elif any(word in text for word in ["nap", "break", "rest"]):
        return "Recovery", 0.8
    elif any(word in text for word in ["gym", "run", "exercise", "cricket"]):
        return "Physical Activity", 0.9
    else:
        return "Work", 0.6  # default fallback
"""

# categorizer.py

from transformers import pipeline

# Create zero-shot classifier using a pre-trained model
classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

# Define the event tags
TAGS = ["Focus", "Work", "Recovery", "Physical Activity"]

def categorize_event(title: str, description: str):
    """
    Categorizes an event into one of the defined TAGS.
    
    Args:
        title (str): Event title
        description (str): Event description

    Returns:
        tag (str): The most likely category
        confidence (float): Confidence score (0-1)
    """
    text = f"{title}. {description}"  # Combine title + description
    result = classifier(text, candidate_labels=TAGS)
    
    best_tag = result["labels"][0]
    confidence = result["scores"][0]
    
    return best_tag, confidence
