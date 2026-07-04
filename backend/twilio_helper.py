from twilio.rest import Client
from dotenv import load_dotenv
import os

load_dotenv()

# Load credentials from .env
ACCOUNT_SID    = os.getenv('TWILIO_ACCOUNT_SID')
AUTH_TOKEN     = os.getenv('TWILIO_AUTH_TOKEN')
TWILIO_NUMBER  = os.getenv('TWILIO_PHONE_NUMBER')
CONTACTS       = os.getenv('EMERGENCY_CONTACTS', '').split(',')
POLICE_NUMBER  = os.getenv('POLICE_NUMBER')

client = Client(ACCOUNT_SID, AUTH_TOKEN)

def make_emergency_calls():
    """Call police + all emergency contacts"""
    results = []
    
    # Combine police + contacts into one list
    all_numbers = [POLICE_NUMBER] + CONTACTS
    # Remove empty strings if any
    all_numbers = [n.strip() for n in all_numbers if n.strip()]

    for number in all_numbers:
        try:
            call = client.calls.create(
                to=number,
                from_=TWILIO_NUMBER,
                # This message plays when they pick up
                twiml='<Response><Say voice="alice">Emergency alert from SafeHer. A woman needs help. Her location has been sent to you via SMS. Please respond immediately.</Say></Response>'
            )
            print(f"📞 Called {number} → SID: {call.sid}")
            results.append({
                "number": number,
                "status": "called",
                "sid": call.sid
            })
        except Exception as e:
            print(f"❌ Failed to call {number}: {e}")
            results.append({
                "number": number,
                "status": "failed",
                "error": str(e)
            })

    return results


def send_location_sms(latitude, longitude):
    """Send GPS location SMS to all contacts"""
    results = []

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

    # Send to all contacts
    all_numbers = [POLICE_NUMBER] + CONTACTS
    all_numbers = [n.strip() for n in all_numbers if n.strip()]

    for number in all_numbers:
        try:
            sms = client.messages.create(
                to=number,
                from_=TWILIO_NUMBER,
                body=message_body
            )
            print(f"📱 SMS sent to {number} → SID: {sms.sid}")
            results.append({
                "number": number,
                "status": "sent",
                "sid": sms.sid
            })
        except Exception as e:
            print(f"❌ Failed to SMS {number}: {e}")
            results.append({
                "number": number,
                "status": "failed",
                "error": str(e)
            })

    return results