import streamlit as st
import os
import base64
import re
import pandas as pd

EXCEL_FILE = "registration_details.xlsx"

with open(r"static\Crimson_Moon_Zombie_Wasteland.png", "rb") as img:
    encoded = base64.b64encode(img.read()).decode()

st.markdown(f"""
<style>
.stApp {{
    background-image: url("data:image/png;base64,{encoded}");
    background-size: cover;
    background-position: center;
    background-repeat: no-repeat;
    background-attachment: fixed;
}}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
img {
    border: 3px solid #00ff88;
    border-radius: 15px;
    box-shadow: 0 0 15px #00ff88;
}
</style>
""", unsafe_allow_html=True)

#st.title("Code Apocalypse!!!!")
st.image(os.path.join(os.getcwd(),"static","Code Apocalypse_ Survivor Registration.png"))


with st.container(border=True):
    st.title("Welcome to CODE APOCALYPSE, where only the smartest survive!")
    st.write("""
        Get ready for a thrilling coding battle where teams must solve challenging programming problems at every level to advance.
        Each successfully completed challenge brings you closer to the final stage, where you'll face the ultimate challenge!
       
        Whether you're participating 🧟solo or with a teammate🧟🧟‍♀️, bring your:

        🔥Coding skills

        🔥Logical thinking

        🔥Problem-solving abilities
        
        Only the strongest will survive the apocalypse!

        ☠️Do you have what it takes to break the code and escape?""") 

with st.container(border=True):
    st.header("Ready for the survival fight in technotion!!")

participation = st.selectbox("Mention your participation choice:" ,["Individual","Duo"]) 

with st.form(key="registration_details"): 

    st.header("Enter your survivor details")
    name = st.text_input("Enter your name:")
    email = st.text_input("Enter your email:")
    contact = st.text_input("Enter your contact details:")
    college = st.text_input("Enter your college name:")
    domain = st.text_input("Enter your current domain of study:")
    st.caption(" Eg:  'AI&Data science' , 'AI&ML' ")
    year = st.selectbox("Select your current year:",options=["1st Year","2nd Year","3rd Year","4th Year","Graduate"])

    if participation == "Duo":
        st.header("Partner details 🧟🧟‍♀️ :")
        teammate_name = st.text_input("Enter name:",value=None)
        teammate_email = st.text_input("Enter email:",value=None)
        teammate_contact = st.text_input("Enter contact details:", value=None)
        teammate_college = st.text_input("Enter college name:",value=None)
        teammate_domain = st.text_input("Enter current domain of study:",value=None)
        st.caption(" Eg:  'AI&Data science'  , 'AI&ML' ")
        teammate_year = st.selectbox("Select your current year:",options=["1st Year","2nd Year","3rd Year","4th Year","Graduate"],index=None)

    st.header("Your Strategic levelsssss")
    #why = st.text_area("Enter the choice of your coding domain in this event!!!")
    language = st.selectbox("Select your preferred coding language:",options=["Python","C","Java"])
    level = st.select_slider("Choose your coding difficulty level:",options=["Beginner","Intermediate","Advance"])
    st.header("Togglers & Checkboxes")
    #brochure = st.checkbox("You have read the brochure!!!!")
    presence = st.checkbox("Have you read and understood the event rules and guidelines?*")
    agree = st.checkbox("Are you available to participate physically on the event day?*")
    
    #Submit button for form termination
    submit_button = st.form_submit_button(label="Transmit Registration!!!!")
    if submit_button:
        registration_details_fields = [name,email,contact,college,domain,language,level]
        if not all(registration_details_fields):
            st.warning("Please fill all the fields above!!!!!")
            st.stop()
        if participation == "Duo":
            if not all([teammate_name, teammate_email, teammate_contact, teammate_college, teammate_domain, teammate_year]):
                st.warning("Please complete all teammate details!!!!!")
                st.stop()

        email = email.strip().lower()
        email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

        if not re.match(email_pattern, email):
            st.error("Invalid email address!!!!!")
            st.stop()

        contact = contact.strip()

        if not re.fullmatch(r"[6-9][0-9]{9}", contact):
            st.error("Enter a valid 10-digit Indian contact number!!!!!")
            st.stop()
        
        if participation == "Duo":
            teammate_email = teammate_email.strip().lower()
            teammate_contact = teammate_contact.strip()
            if not re.match(email_pattern, teammate_email):
                st.error("Invalid teammate email address!!!!!")
                st.stop()
            if not re.fullmatch(r"[6-9][0-9]{9}", teammate_contact):
                st.error("Enter a valid 10-digit teammate contact number!!!!!")
                st.stop()
            if teammate_email == email:
                st.error("Participant and teammate cannot use the same email!!!!!")
                st.stop()

        if os.path.exists(EXCEL_FILE):
            df = pd.read_excel(EXCEL_FILE)
        else:
            df = pd.DataFrame(columns=["Participation","Name","Email","Contact","College","Domain","Year","Teammate Name","Teammate Email","Teammate Contact","Teammate College","Teammate Domain","Teammate Year","Coding Language","Difficulty Level"])
                
        if email in df["Email"].astype(str).str.lower().values:
            st.error("This email is already registered!!!!!")
            st.stop()

        if participation == "Duo" and teammate_email in df["Email"].astype(str).str.lower().values:
            st.error("Teammate email is already registered!!!!!")
            st.stop()

        new_registration = {"Participation": participation,"Name": name,"Email": email,"Contact": contact,"College": college,
                            "Domain": domain,"Year": year,"Teammate Name": teammate_name if participation == "Duo" else None,
            "Teammate Email": teammate_email if participation == "Duo" else None,
            "Teammate Contact": teammate_contact if participation == "Duo" else None,
            "Teammate College": teammate_college if participation == "Duo" else None,
            "Teammate Domain": teammate_domain if participation == "Duo" else None,
            "Teammate Year": teammate_year if participation == "Duo" else None,
            "Coding Language": language,
            "Difficulty Level": level
        }

        df = pd.concat([df, pd.DataFrame([new_registration])], ignore_index=True)
        df.to_excel(EXCEL_FILE, index=False)

        st.snow()
        st.image(os.path.join(os.getcwd(), "static", "welcome_card.jpeg"))
        st.title("Survival code defeat begins....")
        st.success("Registration completed successfully!!!!!")