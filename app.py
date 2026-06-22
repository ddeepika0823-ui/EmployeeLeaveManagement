import streamlit as st

st.title("Employee Leave Management System")

employee_name = st.text_input("Employee Name")

leave_type = st.selectbox(
    "Leave Type",
    ["Casual Leave", "Sick Leave", "Earned Leave"]
)

start_date = st.date_input("Start Date")
end_date = st.date_input("End Date")

reason = st.text_area("Reason for Leave")

if st.button("Submit Leave Request"):
    st.success("Leave Request Submitted Successfully!")

    st.write("### Leave Details")
    st.write("Employee Name:", employee_name)
    st.write("Leave Type:", leave_type)
    st.write("Start Date:", start_date)
    st.write("End Date:", end_date)
    st.write("Reason:", reason)