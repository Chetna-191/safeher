from twilio.rest import Client
from dotenv import load_dotenv
import os
import re

load_dotenv()

# Load credentials from .env
ACCOUNT_SID          = os.getenv('TWILIO_ACCOUNT_SID')
AUTH_TOKEN           = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_NUMBER        = os.getenv('TWILIO_PHONE_NUMBER')
CONTACTS             = os.getenv('EMERGENCY_CONTACTS', '').split(',')
POLICE_NUMBER        = os.getenv('POLICE_NUMBER')
DEFAULT_COUNTRY_CODE = os.getenv('DEFAULT_COUNTRY_CODE', '+91')


def _get_twilio_client():
    """Create a Twilio REST client when credentials are configured."""
    if not ACCOUNT_SID or not AUTH_TOKEN or not TWILIO_NUMBER:
        return None
    return Client(ACCOUNT_SID, AUTH_TOKEN)


def _normalize_phone(raw):
    """Normalize a phone string to E.164 and skip empty or demo placeholders."""
    if not raw:
        return None
    cleaned = re.sub(r'[^\d+]', '', str(raw).strip())
    digits = re.sub(r'\D', '', cleaned)
    if not digits or len(digits) < 7:
        return None
    # Skip 555 US fictional demo numbers from default UI placeholders
    if '+1555' in cleaned or digits.startswith('555'):
        return None

    if cleaned.startswith('+'):
        return '+' + digits
    if digits.startswith('0') and len(digits) == 11:
        return DEFAULT_COUNTRY_CODE + digits[1:]
    if len(digits) == 10:
        return DEFAULT_COUNTRY_CODE + digits
    return '+' + digits


def _collect_numbers(extra_contacts=None):
    """Combine configured police/emergency numbers with optional user-provided contacts."""
    raw_numbers = [POLICE_NUMBER] + list(CONTACTS)
    if extra_contacts:
        for item in extra_contacts:
            if isinstance(item, dict):
                raw_numbers.append(item.get('phone'))
            else:
                raw_numbers.append(item)

    seen = set()
    all_numbers = []
    for raw in raw_numbers:
        normalized = _normalize_phone(raw)
        if normalized and normalized not in seen:
            seen.add(normalized)
            all_numbers.append(normalized)
    return all_numbers


def make_emergency_calls(extra_contacts=None):
    """Call police + all emergency contacts."""
    results = []
    client = _get_twilio_client()
    all_numbers = _collect_numbers(extra_contacts)

    if not client:
        return [{"status": "failed", "error": "Twilio credentials not configured"}]

    for number in all_numbers:
        try:
            call = client.calls.create(
                to=number,
                from_=TWILIO_NUMBER,
                # This message plays when they pick up
                twiml='<Response><Say voice="alice">Emergency alert from SafeHer. A woman needs help. Her location has been sent to you via SMS. Please respond immediately.</Say></Response>'
            )
            print(f"Called {number} -> SID: {call.sid}")
            results.append({
                "number": number,
                "status": "called",
                "sid": call.sid
            })
        except Exception as e:
            print(f"Failed to call {number}: {e}")
            results.append({
                "number": number,
                "status": "failed",
                "error": str(e)
            })

    return results


def send_location_sms(latitude, longitude, extra_contacts=None):
    """Send GPS location SMS to all contacts."""
    results = []
    client = _get_twilio_client()
    all_numbers = _collect_numbers(extra_contacts)

    if not client:
        return [{"status": "failed", "error": "Twilio credentials not configured"}]

    # Build Google Maps link
    if latitude != 'Unknown' and longitude != 'Unknown':
        maps_link = f"https://maps.google.com/?q={latitude},{longitude}"
    else:
        maps_link = "Location unavailable"

    message_body = f"""🚨 EMERGENCY ALERT — SafeHer SOS
    
A woman needs immediate help!
📍 Live Location: {maps_link}

Please call her or contact police immediately.
This is an automated emergency alert."""

    for number in all_numbers:
        try:
            sms = client.messages.create(
                to=number,
                from_=TWILIO_NUMBER,
                body=message_body
            )
            print(f"SMS sent to {number} -> SID: {sms.sid}")
            results.append({
                "number": number,
                "status": "sent",
                "sid": sms.sid
            })
        except Exception as e:
            print(f"Failed to SMS {number}: {e}")
            results.append({
                "number": number,
                "status": "failed",
                "error": str(e)
            })

    return results