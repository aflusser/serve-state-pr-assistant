import streamlit as st
from prompts import generate_groupme_message, generate_instagram_caption

st.title("Serve State PR Assistant")

tab1, tab2 = st.tabs(["GroupMe", "Instagram"])

with tab1:
    st.write("Generate a GroupMe announcement to promote an upcomming service event.")

    with st.form("groupme_form"):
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
        groupme_submitted = st.form_submit_button("Generate GroupMe Message")

    if groupme_submitted:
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


with tab2:
    st.write("Generate an Instagram caption recapping a completed event.")

    with st.form("instagram_form"):
        ig_event_name = st.text_input("Event Name", key="ig_name")
        ig_event_date = st.date_input("Event Date", key="ig_date")
        ig_location = st.text_input("Location", key="ig_location")
        ig_volunteer_count = st.number_input("Number of Volunteers Who Attended", min_value=1, step=1, key="ig_volunteers")
        ig_service_hours = st.number_input("Service Hours Earned Per Volunteer", min_value = 0.0, step=0.5, key="ig_hours")
        ig_highlight = st.text_area("What did the group accomplish?", key="ig_highlight")
        ig_include_hashtags = st.checkbox("Include hashtags", value=True, key="ig_hashtags")

        instagram_submitted = st.form_submit_button("Generate Instagram Caption")

        if instagram_submitted:
            st.subheader("Generated Caption")
            with st.spinner("Gnerating..."):
                caption = generate_instagram_caption(
                    event_name=ig_event_name,
                    event_date=ig_event_date,
                    location=ig_location,
                    volunteer_count=ig_volunteer_count,
                    service_hours=ig_service_hours,
                    highlight=ig_highlight,
                    include_hashtags=ig_include_hashtags
                )
            st.write(caption)