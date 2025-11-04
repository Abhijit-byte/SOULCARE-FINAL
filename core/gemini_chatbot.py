import requests
import os
from django.conf import settings
from django.utils import timezone
from .mental_health_analyzer import analyze_mental_health_text, get_instant_recommendations
from .models import MentalHealthAlert, InstantRecommendation, UserProfile, Doctor


# Load API key from environment or settings
API_KEY = os.environ.get('GEMINI_API_KEY') or getattr(settings, 'GEMINI_API_KEY', '')
MODEL = 'gemini-2.0-flash-exp'

# Fallback responses
FALLBACK_RESPONSES = [
    'I understand. Please talk to a doctor for better support.',
    'I am here to listen. Please share what you are feeling.',
    'Thank you for trusting me with this. Please consider reaching out to a professional.',
]


def query_gemini_api(user_text, user):
    '''
    Query Gemini API for chatbot response and analyze for mental health concerns
    Returns: bot_response (string)
    '''
    
    if not user_text or not isinstance(user_text, str):
        return 'Please share your thoughts or concerns.'
    
    # Analyze text for mental health keywords
    severity, keywords = analyze_mental_health_text(user_text, user=user)
    
    # Create instant recommendations if mental health issue detected
    if severity:
        recommendations = get_instant_recommendations(severity)
        for rec in recommendations:
            try:
                InstantRecommendation.objects.create(
                    user=user,
                    activity_type=rec['type'],
                    title=rec['title'],
                    youtube_url=rec['youtube_url'],
                    bonus_points=rec['bonus_points']
                )
            except Exception as e:
                print(f"Error creating recommendation: {e}")
    
    # Query Gemini API for response
    bot_response = _get_gemini_response(user_text)
    return bot_response


def _get_gemini_response(user_text):
    '''
    Internal function to query Gemini API
    Returns: response text or fallback response
    '''
    
    if not API_KEY:
        print("Warning: GEMINI_API_KEY not configured")
        return FALLBACK_RESPONSES[0]
    
    url = f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent?key={API_KEY}'
    headers = {'Content-Type': 'application/json'}
    
    # System prompt for compassionate mental health support
    system_prompt = '''You are a compassionate mental health support chatbot. 
    - Be empathetic and supportive
    - Listen actively
    - Encourage professional help when needed
    - Never diagnose or prescribe
    - Keep responses concise (2-3 sentences)
    - Never mention that you are AI'''
    
    payload = {
        'contents': [{
            'parts': [{
                'text': f'{system_prompt}\n\nUser: {user_text}'
            }]
        }],
        'generationConfig': {
            'temperature': 0.7,
            'maxOutputTokens': 200,
        }
    }
    
    try:
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=15  # 15 second timeout
        )
        response.raise_for_status()  # Raise exception for bad status codes
        
        data = response.json()
        
        # Extract response safely
        candidates = data.get('candidates', [])
        if not candidates:
            return FALLBACK_RESPONSES[1]
        
        content = candidates[0].get('content', {})
        parts = content.get('parts', [])
        if not parts:
            return FALLBACK_RESPONSES[1]
        
        bot_response = parts[0].get('text', FALLBACK_RESPONSES[1])
        return bot_response.strip()
        
    except requests.exceptions.Timeout:
        print("Gemini API timeout")
        return 'Connection timeout. Please try again later.'
    except requests.exceptions.ConnectionError:
        print("Gemini API connection error")
        return 'Network error. Please check your connection.'
    except requests.exceptions.HTTPError as e:
        print(f"Gemini API HTTP error: {e.response.status_code}")
        if e.response.status_code == 401:
            return 'Authentication error. Please contact administrator.'
        elif e.response.status_code == 429:
            return 'Too many requests. Please wait a moment.'
        return FALLBACK_RESPONSES[2]
    except Exception as e:
        print(f"Gemini API error: {str(e)}")
        return FALLBACK_RESPONSES[2]


def notify_staff_about_alert(user, alert):
    '''
    Notify doctor and institute manager about mental health alert
    '''
    try:
        profile = UserProfile.objects.get(user=user)
        
        # Mark institute as notified if user has institute
        if profile.institute:
            alert.institute_notified = True
        
        # Find and notify doctor in same institute
        if profile.institute:
            doctors = Doctor.objects.filter(
                institute=profile.institute,
                status='approved'
            )
            if doctors.exists():
                alert.doctor_notified = True
        
        alert.save()
    except UserProfile.DoesNotExist:
        print(f"UserProfile not found for user {user.username}")
    except Exception as e:
        print(f"Error notifying staff: {e}")
