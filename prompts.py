from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_groupme_message(event_name, event_date, location, volunteer_count, service_hours, description):
    prompt = f"""You are writing a GroupMe announcement for a college community service club called Serve State.
    The message should be exciting, concise, and encourage members to attend.
    
    Event details:
    - Event name: {event_name}
    - Date: {event_date}
    - Location: {location}
    - Expected volunteers {volunteer_count}
    - Estimated service hourse: {service_hours}
    - Description: {description}

    Write a short GroupMe announcement (3-5 sentences) promoting this event. Use 1-2 emojis naturally.
    Do not use hashtags - this is GroupMe, not Instagram. End with a call to action encouraging members to sign up or show up.
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content