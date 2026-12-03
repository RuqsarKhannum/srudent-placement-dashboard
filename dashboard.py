import streamlit as st
from PIL import Image
import pandas as pd
from fpdf import FPDF

# ---------- Header Section ----------
# Create two columns: one for logo, one for name + address
col1, col2 = st.columns([1,4])

with col1:
    st.image("hkbkclgof engineering.png", width=100)

with col2:
    st.markdown("<h2><b>HKBK College of Engineering</b></h2>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:14px; color:gray;'>Nagawara, Bengaluru - 560045</p>", unsafe_allow_html=True)

# Portal Title (only once, below the header row)
st.title("7th Sem Placement Web Portal")

# Sidebar logo
st.sidebar.image("hkbkclgof engineering.png", width=120)

# ---------- Load Excel Data ----------
df = pd.read_excel("students.xlsx")

# ---------- Sidebar Navigation ----------
menu = st.sidebar.radio("Navigation", ["All Students", "Search by USN", "Drive Details"])

# ---------- All Students ----------
if menu == "All Students":
    st.subheader("All Students Data")
    st.dataframe(df)

# ---------- Search by USN ----------
elif menu == "Search by USN":
    usn = st.text_input("Enter Student USN")
    if usn:
        student = df[df['USN'] == usn]
        if not student.empty:
            st.subheader("Student Card")
            st.markdown(f"""
            <div style="border:2px solid #4CAF50; padding:15px; border-radius:10px; background-color:#f9f9f9;">
                <h3>{student.iloc[0]['Name']} ({student.iloc[0]['USN']})</h3>
                <p><b>CGPA:</b> {student.iloc[0]['CGPA']}</p>
                <p><b>Placement Training:</b> {student.iloc[0]['Placement Training']}</p>
                <p><b>Soft Skills:</b> {student.iloc[0]['Soft Skills']}</p>
                <p><b>Attendance:</b> {student.iloc[0]['Attendance']}%</p>
                <p><b>Grades:</b> {student.iloc[0]['Grades']}</p>
                <p><b>Drive Registered:</b> {student.iloc[0]['Drive Registered']}</p>
                <p><b>Drive Attendance:</b> {student.iloc[0]['Drive Attendance']}</p>
            </div>
            """, unsafe_allow_html=True)

            # ---------- PDF Download Button ----------
            pdf = FPDF()
            pdf.add_page()

            # Logo + College Name + Address in PDF
            pdf.image("hkbkclgof engineering.png", x=10, y=8, w=30)
            pdf.set_font("Arial", 'B', 16)
            pdf.cell(200, 10, txt="HKBK College of Engineering", ln=True, align='C')

            pdf.set_font("Arial", '', 10)
            pdf.cell(200, 10, txt="Nagawara, Bengaluru - 560045", ln=True, align='C')

            # Portal Title
            pdf.set_font("Arial", 'I', 12)
            pdf.cell(200, 10, txt="7th Sem Placement Web Portal", ln=True, align='C')
            pdf.ln(20)

            # Student details
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt=f"{student.iloc[0]['Name']} ({student.iloc[0]['USN']})", ln=True, align='C')
            pdf.cell(200, 10, txt=f"CGPA: {student.iloc[0]['CGPA']}", ln=True)
            pdf.cell(200, 10, txt=f"Placement Training: {student.iloc[0]['Placement Training']}", ln=True)
            pdf.cell(200, 10, txt=f"Soft Skills: {student.iloc[0]['Soft Skills']}", ln=True)
            pdf.cell(200, 10, txt=f"Attendance: {student.iloc[0]['Attendance']}%", ln=True)
            pdf.cell(200, 10, txt=f"Grades: {student.iloc[0]['Grades']}", ln=True)
            pdf.cell(200, 10, txt=f"Drive Registered: {student.iloc[0]['Drive Registered']}", ln=True)
            pdf.cell(200, 10, txt=f"Drive Attendance: {student.iloc[0]['Drive Attendance']}", ln=True)

            pdf_output = pdf.output(dest='S').encode('latin-1')

            st.download_button(
                label="📥 Download Student Card as PDF",
                data=pdf_output,
                file_name=f"{student.iloc[0]['USN']}_card.pdf",
                mime="application/pdf"
            )
        else:
            st.warning("No student found!")

# ---------- Drive Details ----------
elif menu == "Drive Details":
    drive = st.selectbox("Select Drive", df['Drive Registered'].unique())
    drive_data = df[df['Drive Registered'] == drive]
    st.subheader(f"Students Registered for {drive}")
    st.dataframe(drive_data)

    present = drive_data[drive_data['Drive Attendance'] == "Present"]
    absent = drive_data[drive_data['Drive Attendance'] == "Absent"]

    st.write("✅ Present:", present['Name'].tolist())
    st.write("❌ Absent:", absent['Name'].tolist())

# ---------- Summary Stats ----------
st.sidebar.subheader("Summary Stats")
st.sidebar.metric("Total Students", len(df))
st.sidebar.metric("Average CGPA", round(df['CGPA'].mean(), 2))
