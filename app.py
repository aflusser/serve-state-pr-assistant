import streamlit as st
from prompts import generate_groupme_message

st.title("Serve State PR Assistant")
st.write("Generate GroupMe announcements for club events.")

with st.form("event_form"):
    # Event name
    event_name = st.text_input("Event Name")

    # Event date
    event_date = st.date_input("Event Date")

    # Event time
    col1, col2 = st.columns(2)
    with col1:
        start_time = st.text_input("Start Time")
    with col2:
        end_time = st.text_input("End Time")

    # Event location
    location = st.text_input("Location")

    # If unlimited capacity
    unlimited_capacity = st.checkbox("Unlimited volunteer capacity")
    max_volunteers = None

    # Otherwise, what is capacity
    if not unlimited_capacity:
        max_volunteers = st.number_input("Maximum Number of Volunteers", min_value=1, step=1)

    # Number of service hours
    service_hours = st.number_input("Number of Service Hours (earned per volunteer)", min_value=0.0, step=0.5)

    # Event description
    description = st.text_area("Short Description")

    # Submit button
    submitted = st.form_submit_button("Generate GroupMe Message")

if submitted:
    st.subheader("Generated Message")
    with st.spinner("Generating..."):
        message = generate_groupme_message(
            event_name=event_name,
            event_date=event_date,
            start_time=start_time,
            end_time=end_time,
            location=location,
            max_volunteers=max_volunteers,
            service_hours=service_hours,
            description=description
        )
    st.write(message)