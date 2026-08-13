import streamlit as st
from prompts import generate_groupme_message

st.title("Serve State PR Assistant")
st.write("Generate GroupMe announcements for club events.")

with st.form("event_form"):
    event_name = st.text_input("Event Name")
    event_date = st.date_input("Event Date")
    location = st.text_input("Location")
    volunteer_count = st.number_input("Number of Volunteers", min_value=0, step=1)
    service_hours = st.number_input("Total Service Hours", min_value=0.0, step=0.5)
    description = st.text_area("Short Description")

    submitted = st.form_submit_button("Generate GroupMe Message")

if submitted:
    st.subheader("Generated Message")
    with st.spinner("Generating..."):
        message = generate_groupme_message(
            event_name, event_date, location, volunteer_count, service_hours, description
        )
    st.write(message)