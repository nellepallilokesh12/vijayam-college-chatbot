import streamlit as st
import requests
import pandas as pd
import os

# Page configuration
st.set_page_config(
    page_title="Vijayam College Chatbot",
    page_icon="🎓"
)

st.markdown("""
<style>
[data-testid="stAppViewContainer"] {
    background-color: #4E342E !important;
}

h1, h2, h3, p, label {
    color: white !important;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🎓 Vijayam Institute")
    st.write("📞 +91 9347732636")
    st.write("📧 vijayam2023@cgmail.com")

    if st.button("🗑️ Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Read college information
with open("college_data.txt", "r", encoding="utf-8") as file:
    college_data = file.read()
    # Main heading
st.title("Vijayam Institute of Technology")

st.subheader("AI College Enquiry Assistant")

st.write("Welcome! Ask me anything about college.")

# FAQ Section
with st.expander("❓ Frequently Asked Questions"):
    st.write("📚 Courses Offered")
    st.write("💰 Fee Structure")
    st.write("🏠 Hostel Facilities")
    st.write("🎯 Placements")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Courses", "15+")

with col2:
    st.metric("Students", "3000+")

with col3:
    st.metric("Placement", "90%")
# Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

import os

image_path = os.path.join(
    os.path.dirname(__file__),
    "assets",
    "college_logo.jpeg"
)

if os.path.exists(image_path):
    st.image(image_path, use_container_width=True)
else:
    st.warning("College logo not found.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Chatbot section
st.subheader("Ask Your Question")

# Student question input
question = st.chat_input(
    "Ask your college question...",
    key="college_question_input"
)

if question:

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    system_prompt = f"""
    You are an AI College Enquiry Assistant
    for Vijayam Institute of Technology,
    Chittoor, Andhra Pradesh.

    Use only this college information:
    {college_data}

    If information is unavailable,
    tell the student to contact the college office.
    """

    messages = [
        {"role": "system", "content": system_prompt}
    ] + st.session_state.messages

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3.2:1b",
                "messages": messages,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        answer = response.json()["message"]["content"]

        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

    except Exception as e:
        st.error(f"Error: {e}")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# College chatbot interface
st.title("Vijayam Institute of Technology")
st.subheader("AI College Enquiry Assistant")

st.write("Welcome! Ask me anything about college.")

st.success("🎓 Admissions Open for Academic Year 2026-27")

# FAQ Section
with st.expander("❓ Frequently Asked Questions"):
    st.write("📚 Courses Offered")
    st.write("💰 Fee Structure")
    st.write("🏠 Hostel Facilities")
    st.write("🎯 Placements")

with st.expander("🏛 Departments"):
    st.write("💻 Computer Science Engineering (CSE)")
    st.write("🤖 AI & Machine Learning")
    st.write("🤖 AI & Data Science")
    st.write("📡 Electronics & Communication Engineering")
    st.write("⚡ Electrical Engineering")

    st.subheader("📊 Placement Statistics")

placement_data = {
    "Placed": [90],
    "Higher Studies": [5],
    "Others": [5]
}

st.bar_chart(placement_data)

with st.expander("🏢 Top Recruiters"):
    st.write("✅ TCS")
    st.write("✅ Infosys")
    st.write("✅ Wipro")
    st.write("✅ Cognizant")
    st.write("✅ Tech Mahindra")    

with st.expander("🎓 Scholarships"):
    st.write("✅ Merit Scholarships")
    st.write("✅ Government Scholarships")
    st.write("✅ Fee Reimbursement")
    st.write("✅ Minority Scholarships")

with st.expander("🏠 Hostel Facilities"):
    st.write("✅ Separate Hostels for Boys and Girls")
    st.write("✅ Wi-Fi Facility")
    st.write("✅ Mess Facility")
    st.write("✅ 24/7 Security")

with st.expander("🚌 Transport Facilities"):
    st.write("✅ College Bus Service")
    st.write("✅ Multiple Routes")
    st.write("✅ Experienced Drivers")

with st.expander("📚 Library"):
    st.write("✅ Digital Library")
    st.write("✅ Reference Books")
    st.write("✅ Journals & Magazines")

with st.expander("🏆 College Achievements"):
    st.write("✅ NAAC Accredited")
    st.write("✅ Good Placement Record")
    st.write("✅ Industry Collaborations")

with st.expander("📅 Academic Calendar"):
    st.write("Semester Start: June")
    st.write("Mid Exams: September")
    st.write("Final Exams: November")

with st.expander("📞 Important Contacts"):
    st.write("Principal: +91 9959934054")
    st.write("Admissions: +91 9347732636")
    st.write("Hostel Office: +91 XXXXX XXXXX")

with st.expander("⭐ Student Reviews"):
    st.write("★★★★★ Good placements")
    st.write("★★★★★ Excellent faculty")
    st.write("★★★★☆ Good infrastructure")

with st.expander("🏠 Hostel Fees"):
    st.write("Boys Hostel Fee: ₹60,000/year")
    st.write("Girls Hostel Fee: ₹60,000/year")
    st.write("Mess Charges Included")

with st.expander("🚌 Transport Fees"):
    st.write("Within 10 km: ₹10,000/year")
    st.write("10-20 km: ₹15,000/year")
    st.write("Above 20 km: ₹20,000/year")

with st.expander("🏫 Campus Facilities"):
    st.write("✅ Smart Classrooms")
    st.write("✅ Computer Labs")
    st.write("✅ Seminar Halls")
    st.write("✅ Sports Ground")
    st.write("✅ Cafeteria")

with st.expander("🌟 Why Choose Vijayam Institute"):
    st.write("✅ Experienced Faculty")
    st.write("✅ Good Placements")
    st.write("✅ Modern Infrastructure")
    st.write("✅ Industry Training")

    st.subheader("🌐 Follow Us")

st.write("Facebook: facebook.com/vijayam institute of technology")
st.write("Instagram: instagram.com/vijayam_official")
st.write("YouTube: youtube.com/vijayam institute of technology chittoor")

# Quick Access
st.subheader("⚡ Quick Access")

col1, col2, col3, col4 = st.columns(4)

if col1.button("📚 Courses"):
    st.success("Available Courses")
    st.write("• CSE")
    st.write("• CSE (AI & ML)")
    st.write("• CSE (AI & ds)")
    st.write("• EEE")
    st.write("• ECE")

if col2.button("💰 Fees"):
    st.success("Fee Structure")
    st.write("B.Tech: ₹120,000 per year")
    st.write("Hostel: ₹60,000 per year")

if col3.button("🏠 Hostel"):
    st.success("Hostel Facilities")
    st.write("✅ Boys Hostel")
    st.write("✅ Girls Hostel")
    st.write("✅ WiFi")
    st.write("✅ Mess Facility")

if col4.button("🎯 Placements"):
    st.success("Placement Information")
    st.write("✅ 90% Placement Support")
    st.write("✅ Training Programs")
    st.write("✅ Mock Interviews")

    st.write("📍 Chittoor, Andhra Pradesh,India")

    st.subheader("📞 Contact Information")

    st.write("📱 Phone: +91 9347732636")
    st.write("📧 Email: vijayam2023@gmail.com")
    st.write("🌐 Website: www.vijayam.edu")

    st.subheader("📝 Admission Enquiry Form")

    name = st.text_input("Student Name")
phone = st.text_input("Phone Number")
email = st.text_input("Email")
query = st.text_area("Your Question")

if st.button("Submit Enquiry"):
    st.success("✅ Enquiry Submitted Successfully!")

    st.subheader("⭐ Student Feedback")

feedback = st.text_area("Share your feedback")

if st.button("Submit Feedback"):

    feedback_data = pd.DataFrame({
        "Feedback": [feedback]
    })

    if os.path.exists("feedback.csv"):
        feedback_data.to_csv(
            "feedback.csv",
            mode="a",
            header=False,
            index=False
        )
    else:
        feedback_data.to_csv(
            "feedback.csv",
            index=False
        )

    st.success("Thank you for your feedback!")

name = st.text_input("Student Name", key="student_name")
phone = st.text_input("Phone Number", key="student_phone")
email = st.text_input("Email", key="student_email")
query = st.text_area("Your Question", key="student_query")

if st.button("Submit Enquiry", key="submit_enquiry"):

    if not name:
        st.warning("⚠ Enter Student Name")

    elif not phone:
        st.warning("⚠ Enter Phone Number")

    elif not email:
        st.warning("⚠ Enter Email")

    elif not query:
        st.warning("⚠ Enter Your Question")

    else:
     data = {
        "Name": [name],
        "Phone": [phone],
        "Email": [email],
        "Query": [query]
    }

    df = pd.DataFrame(data)

    file_name = "enquiries.csv"

    if os.path.exists(file_name):
        df.to_csv(file_name, mode="a", header=False, index=False)
    else:
        df.to_csv(file_name, index=False)

    st.success("✅ Enquiry Submitted Successfully!")

    st.subheader("📸 College Gallery")


    st.success("🎓 Admissions Open for 2026-27")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Courses", "5+")

with col2:
    st.metric("Students", "1000+")

with col3:
    st.metric("Placement", "90%")

# Display previous messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# Student question input

if question:
    with st.chat_message("user"):
        st.write(question)

    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    system_prompt = f"""
    You are an AI College Enquiry Assistant
    for Vijayam Institute of Technology,
    Chittoor, Andhra Pradesh, India.

    Use only this college information:
    {college_data}

    If information is unavailable,
    tell the student to contact the college office.
    """

    messages = [
        {"role": "system", "content": system_prompt}
    ] + st.session_state.messages

    try:
        response = requests.post(
            "http://localhost:11434/api/chat",
            json={
                "model": "llama3.2:1b",
                "messages": messages,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()

        answer = response.json()["message"]["content"]

        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.messages.append(
            {"role": "assistant", "content": answer}
        )

    except Exception as e:
        st.error(f"Error: {e}")

        st.markdown("---")
st.caption("© 2026 Vijayam Institute of Technology | AI College Enquiry Assistant")