from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# GroupMe generator
def generate_groupme_message(event_name, event_date, start_time, end_time, location, max_volunteers, service_hours, description):
    if max_volunteers:
        capacity_line = f"- Volunteer capacity: limited to {max_volunteers} volunteers"
    else:
        capacity_line = "- Volunteer capacity: unlimited, all are welcome"

    prompt = f"""You are a Serve State club officer writing a GroupMe announcement to recruit volunteers for an upcoming service event.
    Write like a real student officer talking to friends in a group chat - warm, genuine, a little casual, not corporate or overly formal.
    Avoid generic phrases like "Get ready to make a difference" or "We can't wait to see you there."
    Vary your sentence structure so it doesn't sound templated.
    
    Event details:
    - Event name: {event_name}
    - Date: {event_date}
    - Time: {start_time} to {end_time}
    - Location: {location}
    {capacity_line}
    - Service hours earned per volunteer: {service_hours}
    - Description: {description}

    Write a short GroupMe announcement (3-5 sentences). Use 1-2 emojis naturally, not one per sentence.
    Do not use hashtags. Mention the service hours members will earn.
    If capacity is limited, create light urgency about signing up soon; if unlimited, emphasize everyone is welcome.
    End the message with exactly this line on its own, unchanged: "Sign up here: [insert sign up link here]"
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content



# Instagram caption generator
def generate_instagram_caption(event_name, event_date, location, volunteer_count, service_hours, highlight, include_hashtags):
    hashtag_instructions = (
        "End with 4-6 relevant hashtags on their own line (e.g. community service, volunteering, the club name, the type of service). The last 1-2 hashtags should be funny."
        if include_hashtags
        else "Do not include any hashtags."
    )

    prompt = f"""You are a Serve State club officer writing an Instagram caption recapping a service event that just happened.
    Write like a real student officer, proud of what the group accomplished - warm and genuine, not corporate or overly formal.
    Avoid generic phrases like "What an amazing day" or "We are so grateful."
    Vary sentence structure so it doesn't sound templated.
    
    Event details:
    - Event name: {event_name}
    - Date: {event_date}
    - Location: {location}
    - Volunteers who attended: {volunteer_count}
    - Time spent volunteering: {service_hours}
    - What the group accomplished: {highlight}

    Write a short Instagram caption (3-5 sentences) recapping this event in past tense, highlighting the group's impact.
    Use 1-2 emojis naturally. {hashtag_instructions}
    """

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content