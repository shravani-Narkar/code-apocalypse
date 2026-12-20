import streamlit as st
import os
import base64
import re
from supabase import create_client

TABLE = "registrations"

YEARS = ["1st Year", "2nd Year", "3rd Year", "4th Year", "Graduate"]
EMAIL_PATTERN = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
PHONE_PATTERN = r"[6-9][0-9]{9}"


@st.cache_data
def get_base64(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def clean(value):
    """Strip whitespace; return None if empty."""
    return (value or "").strip() or None


# ---------------------------------------------------------------
# STORAGE LAYER (Supabase)
# ---------------------------------------------------------------
@st.cache_resource
def get_client():
    return create_client(st.secrets["SUPABASE_URL"], st.secrets["SUPABASE_KEY"])


def email_exists(email):
    """True if email is already used as a participant OR a teammate email."""
    sb = get_client()
    a = sb.table(TABLE).select("id").eq("email", email).limit(1).execute()
    if a.data:
        return True
    b = sb.table(TABLE).select("id").eq("teammate_email", email).limit(1).execute()
    return bool(b.data)


def save_registration(record):
    """Returns 'ok' or 'duplicate'. Other errors are raised."""
    try:
        get_client().table(TABLE).insert(record).execute()
        return "ok"
    except Exception as e:
        msg = str(e).lower()
        if "23505" in msg or "duplicate" in msg or "unique" in msg:
            return "duplicate"
        raise


# ---------------------------------------------------------------
# Background + styling
# ---------------------------------------------------------------
encoded = get_base64(os.path.join("static", "Crimson_Moon_Zombie_Wasteland.png"))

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

st.image(os.path.join("static", "Code Apocalypse_ Survivor Registration.png"))

with st.container(border=True):
    
    st.image(os.path.join("static", "all_logos.png"))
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

participation = st.selectbox("Mention your participation choice:", ["Individual", "Duo"])

# Safe defaults (stay None for Individual)
teammate_name = teammate_email = teammate_contact = None
teammate_college = teammate_domain = teammate_year = None

# ---------------------------------------------------------------
# Form
# ---------------------------------------------------------------
with st.form(key="registration_details"):

    st.header("Enter your survivor details")
    name = st.text_input("Enter your name:", max_chars=60)
    email = st.text_input("Enter your email:", max_chars=100)
    contact = st.text_input("Enter your contact details:", max_chars=10)
    college = st.text_input("Enter your college name:", max_chars=100)
    domain = st.text_input("Enter your current domain of study:", max_chars=60)
    st.caption(" Eg:  'AI&Data science' , 'AI&ML' ")
    year = st.selectbox("Select your current year:", options=YEARS)

    if participation == "Duo":
        st.header("Partner details 🧟🧟‍♀️ :")
        teammate_name = st.text_input("Enter name:", value=None, max_chars=60)
        teammate_email = st.text_input("Enter email:", value=None, max_chars=100)
        teammate_contact = st.text_input("Enter contact details:", value=None, max_chars=10)
        teammate_college = st.text_input("Enter college name:", value=None, max_chars=100)
        teammate_domain = st.text_input("Enter current domain of study:", value=None, max_chars=60)
        st.caption(" Eg:  'AI&Data science'  , 'AI&ML' ")
        teammate_year = st.selectbox("Select your current year:", options=YEARS, index=None)

    st.header("Your Strategic levelsssss")
    language = st.selectbox("Select your preferred coding language:", options=["Python", "C", "Java"])
    #level = st.select_slider("Choose your coding difficulty level:", options=["Beginner", "Intermediate", "Advance"])

    st.header("Togglers & Checkboxes")
    presence = st.checkbox("Have you read and understood the event rules and guidelines?*")
    agree = st.checkbox("Are you available to participate physically on the event day?*")

    submit_button = st.form_submit_button(label="Transmit Registration!!!!")

    if submit_button:
        # ---- 1. Clean inputs ----
        name = (name or "").strip()
        email = (email or "").strip().lower()
        contact = (contact or "").strip()
        college = (college or "").strip()
        domain = (domain or "").strip()

        if participation == "Duo":
            teammate_name = clean(teammate_name)
            teammate_email = (clean(teammate_email) or "").lower() or None
            teammate_contact = clean(teammate_contact)
            teammate_college = clean(teammate_college)
            teammate_domain = clean(teammate_domain)

        # ---- 2. Validate ----
        if not all([name, email, contact, college, domain, language]):
            st.warning("Please fill all the fields above!!!!!")
            st.stop()

        if not (presence and agree):
            st.warning("Please tick both required checkboxes (rules & physical availability)!!!!!")
            st.stop()

        if not re.match(EMAIL_PATTERN, email):
            st.error("Invalid email address!!!!!")
            st.stop()

        if not re.fullmatch(PHONE_PATTERN, contact):
            st.error("Enter a valid 10-digit Indian contact number!!!!!")
            st.stop()

        if participation == "Duo":
            if not all([teammate_name, teammate_email, teammate_contact,
                        teammate_college, teammate_domain, teammate_year]):
                st.warning("Please complete all teammate details!!!!!")
                st.stop()
            if not re.match(EMAIL_PATTERN, teammate_email):
                st.error("Invalid teammate email address!!!!!")
                st.stop()
            if not re.fullmatch(PHONE_PATTERN, teammate_contact):
                st.error("Enter a valid 10-digit teammate contact number!!!!!")
                st.stop()
            if teammate_email == email:
                st.error("Participant and teammate cannot use the same email!!!!!")
                st.stop()

        # ---- 3. Duplicate check + save ----
        double_click = False
        same_person = st.session_state.get("registered_email") == email
        problem = None  # message to show if something blocks registration

        with st.spinner("Transmitting..."):
            try:
                if email_exists(email):
                    if same_person:
                        double_click = True  # same person clicked twice
                    else:
                        problem = "This email is already registered!!!!!"

                if problem is None and not double_click:
                    if participation == "Duo" and email_exists(teammate_email):
                        problem = "Teammate email is already registered!!!!!"

                if problem is None and not double_click:
                    record = {
                        "participation": participation,
                        "name": name,
                        "email": email,
                        "contact": contact,
                        "college": college,
                        "domain": domain,
                        "year": year,
                        "teammate_name": teammate_name,
                        "teammate_email": teammate_email,
                        "teammate_contact": teammate_contact,
                        "teammate_college": teammate_college,
                        "teammate_domain": teammate_domain,
                        "teammate_year": teammate_year,
                        "coding_language": language,
                        #"difficulty_level": level,
                    }
                    result = save_registration(record)

                    if result == "duplicate":
                        if same_person:
                            double_click = True
                        else:
                            problem = "This email (or teammate email) is already registered!!!!!"
                    else:
                        st.session_state["registered_email"] = email

            except Exception:
                problem = "Something went wrong while saving. Please try again in a moment!!!!!"

        if problem:
            st.error(problem)
            st.stop()

        # ---- 4. Success UI ----
        if double_click:
            st.warning("Your registration is already received!")

        st.snow()
        st.image(os.path.join("static", "welcome_card_v2.png"))
        st.title("Survival code defeat begins....")
        st.success("Registration completed successfully!!!!!")