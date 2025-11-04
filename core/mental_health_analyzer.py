import re
from django.utils import timezone


# Crisis keywords and their severity
MENTAL_HEALTH_KEYWORDS = {
    'critical': [
        'suicide', 'kill myself', 'end my life', 'want to die', 
        'no reason to live', 'better off dead', 'not worth living'
    ],
    'high': [
        'self harm', 'cutting', 'hurt myself', 'suicidal', 'hopeless', 
        'worthless', 'can\'t take it', 'give up', 'dont care anymore'
    ],
    'medium': [
        'depressed', 'depression', 'anxiety', 'panic attack', 'stressed out', 
        'overwhelming', 'breakdown', 'falling apart', 'can\'t cope'
    ],
    'low': [
        'worried', 'anxious', 'pressure', 'stressed', 'sad', 
        'upset', 'struggling', 'difficult', 'tired', 'exhausted'
    ],
}


def analyze_mental_health_text(text, user=None):
    '''
    Analyzes text for mental health keywords using word boundary matching
    Returns: (severity, detected_keywords)
    '''
    # Input validation
    if not text or not isinstance(text, str):
        return None, []
    
    text_lower = text.lower().strip()
    if not text_lower:
        return None, []
    
    detected = []
    severity = None
    
    # Check keywords with word boundaries to avoid false positives
    for level in ['critical', 'high', 'medium', 'low']:
        for keyword in MENTAL_HEALTH_KEYWORDS[level]:
            # Use word boundaries (\b) to match whole words only
            if re.search(r'\b' + re.escape(keyword) + r'\b', text_lower):
                detected.append(keyword)
                if not severity:
                    severity = level
    
    # Log critical alerts to database for moderator review
    if severity in ['critical', 'high'] and user:
        try:
            from .models import MentalHealthAlert
            MentalHealthAlert.objects.create(
                user=user,
                detected_keywords=', '.join(set(detected)),  # Remove duplicates
                severity=severity,
                context='User input/chat message',
                message_content=text[:500],  # Store first 500 characters
                doctor_notified=False,
                institute_notified=False
            )
        except Exception as e:
            print(f"Error logging mental health alert: {e}")
    
    return severity, detected


def get_instant_recommendations(severity):
    '''
    Returns immediate activity recommendations based on severity level
    '''
    recommendations = []
    
    if severity in ['critical', 'high']:
        # Emergency/crisis recommendations
        recommendations = [
            {
                'type': 'breathing',
                'title': '5-Minute Emergency Calm Down',
                'description': 'Quick breathing technique for immediate relief',
                'youtube_url': 'https://www.youtube.com/embed/tybOi4hjZFQ',
                'bonus_points': 20
            },
            {
                'type': 'meditation',
                'title': 'Guided Meditation for Anxiety Crisis',
                'description': 'Professional guided meditation for panic attacks',
                'youtube_url': 'https://www.youtube.com/embed/O-6f5wQXSu8',
                'bonus_points': 25
            },
            {
                'type': 'breathing',
                'title': 'Grounding Technique - 5-4-3-2-1',
                'description': 'Sensory grounding exercise for anxiety',
                'youtube_url': 'https://www.youtube.com/embed/1ZYbU82GVz4',
                'bonus_points': 20
            },
        ]
    elif severity == 'medium':
        # Moderate stress/anxiety recommendations
        recommendations = [
            {
                'type': 'yoga',
                'title': 'Yoga for Stress Relief',
                'description': 'Gentle yoga poses to reduce tension',
                'youtube_url': 'https://www.youtube.com/embed/COp7BR_Dvps',
                'bonus_points': 15
            },
            {
                'type': 'music',
                'title': 'Calming Music - Reduce Anxiety',
                'description': 'Ambient relaxation music',
                'youtube_url': 'https://www.youtube.com/embed/1ZYbU82GVz4',
                'bonus_points': 10
            },
            {
                'type': 'meditation',
                'title': 'Mindfulness Meditation - 10 minutes',
                'description': 'Calm your mind with guided mindfulness',
                'youtube_url': 'https://www.youtube.com/embed/z6X3V8AUqpE',
                'bonus_points': 15
            },
        ]
    else:  # Low stress
        # General wellness recommendations
        recommendations = [
            {
                'type': 'exercise',
                'title': 'Quick Mood Booster Exercise',
                'description': 'Quick energizing workout (5-10 minutes)',
                'youtube_url': 'https://www.youtube.com/embed/UBMk30rjy0o',
                'bonus_points': 10
            },
            {
                'type': 'breathing',
                'title': 'Box Breathing Technique',
                'description': 'Simple breathing exercise for focus',
                'youtube_url': 'https://www.youtube.com/embed/tEmt1Znux58',
                'bonus_points': 10
            },
            {
                'type': 'music',
                'title': 'Uplifting Music Playlist',
                'description': 'Feel-good music to boost your mood',
                'youtube_url': 'https://www.youtube.com/embed/jHPOzQZRsD8',
                'bonus_points': 5
            },
        ]
    
    return recommendations
