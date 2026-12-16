import streamlit as st

st.set_page_config(page_title="Campus RAG Chatbot", page_icon="🎓")
st.title("🎓 Campus RAG Chatbot")
st.write("College gurinchi emaina adugu - fees, courses, hostel, placements!")

# Campus knowledge base
DATA = """
Mohan Babu University - Courses: B.Tech CSE, ECE, EEE, Mechanical, Civil, BBA, MBA, BCA.
Fees BTech CSE: 150000 per year.
Fees BTech ECE: 140000 per year.
Fees BTech EEE: 130000 per year.
Fees BBA: 80000 per year.
Fees MBA: 110000 per year.
Fees Hostel: 85000 per year.
Fees Bus Tirupati: 25000 per year.
Fees Exam: 1500 per semester.
Fees Scholarship: Merit ki 50 percent discount.
Hostel: Boys and Girls separate hostels, WiFi, mess available.
Placements: Average package 5 LPA, Highest 24 LPA. Companies: TCS, Infosys, Wipro, Accenture.
Library: Open 8 AM to 9 PM, 50000+ books.
Exam: Semester exams in Nov and April. Hall ticket from student portal.
Transport: Buses from Tirupati, Chittoor, Madanapalli.
Contact: 0877-1234567, info@campus.edu
"""

if "msgs" not in st.session_state:
    st.session_state.msgs = []

q = st.text_input("Nee question type chey:")
if st.button("Ask") and q:
    st.session_state.msgs.append(("You", q))
    ql = q.lower()
    # Simple RAG - keyword search
    lines = [l for l in DATA.split("\n") if any(w in l.lower() for w in ql.split() if len(w)>3)]
    if lines:
        ans = "Naku dorikina info:\n\n" + "\n".join(lines)
    else:
        ans = "Ee info na daggara ledu ra. Admin ki cheppu, add chestham. Try: fees, hostel, placements, courses ani adugu."
    st.session_state.msgs.append(("Bot", ans))

for who, msg in st.session_state.msgs:
    st.write(f"**{who}:** {msg}")
