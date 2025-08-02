from twilio.rest import Client
import random
import os
from dotenv import load_dotenv

load_dotenv()
# Step 1: Generate a 6-digit OTP
otp = str(random.randint(100000, 999999))

# Step 2: Twilio credentials (replace these)
account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_number = os.getenv("TWILIO_PHONE_NUMBER")
    # Your Twilio phone number
recipient_number = "+91 9176081613"  # Recipient mobile number

# Step 3: Send SMS via Twilio
client = Client(account_sid, auth_token)

try:
    message = client.messages.create(
        body=f"Your OTP is {otp}",
        from_=twilio_number,
        to=recipient_number
    )
    print(f"✅ OTP sent successfully! SID: {message.sid}")
    print(f"🔐 OTP: {otp}")  # Only print this for testing; remove in production
except Exception as e:
    print(f"❌ Error sending OTP: {e}")
