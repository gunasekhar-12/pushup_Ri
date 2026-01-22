"""
Simplified Streamlit Application
Real-Time Exercise Monitoring and Feedback System
"""

import streamlit as st
from database import DatabaseManager

# Page configuration
st.set_page_config(
    page_title="Exercise Monitor",
    page_icon="💪",
    layout="wide"
)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_data' not in st.session_state:
    st.session_state.user_data = None
if 'db' not in st.session_state:
    st.session_state.db = DatabaseManager()


def login_page():
    """Display login page."""
    st.title("🏋️ Exercise Monitoring System")
    st.markdown("### Real-Time Pose Estimation & Feedback")
    
    st.markdown("---")
    st.subheader("Login")
    
    col1, col2 = st.columns(2)
    
    with col1:
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login"):
            if username and password:
                success, user_data = st.session_state.db.authenticate_user(username, password)
                if success:
                    st.session_state.logged_in = True
                    st.session_state.user_data = user_data
                    st.success(f"Welcome {user_data['username']}!")
                    st.rerun()
                else:
                    st.error("Invalid credentials!")
            else:
                st.warning("Please enter both username and password")
    
    with col2:
        st.info("""
        **Default Credentials:**
        
        User Account:
        - Username: `user`
        - Password: `user123`
        
        Admin Account:
        - Username: `admin`
        - Password: `admin123`
        """)


def user_dashboard():
    """Display user dashboard."""
    st.title(f"Welcome, {st.session_state.user_data['username']}! 💪")
    
    with st.sidebar:
        st.header("Navigation")
        if st.button("Logout"):
            st.session_state.logged_in = False
            st.session_state.user_data = None
            st.rerun()
    
    st.header("🎯 Exercise Selection")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("Push-Up")
        st.write("Track push-up form and count reps")
        if st.button("Start Push-Up", key="pushup_btn"):
            st.info("Push-up monitoring - Coming soon!")
    
    with col2:
        st.subheader("Hammer Curl")
        st.write("Monitor bilateral arm curls")
        if st.button("Start Hammer Curl", key="curl_btn"):
            st.info("Hammer curl monitoring - Coming soon!")
    
    with col3:
        st.subheader("Squat")
        st.write("Analyze squat depth and form")
        if st.button("Start Squat", key="squat_btn"):
            st.info("Squat monitoring - Coming soon!")


def admin_dashboard():
    """Display admin dashboard."""
    st.title("🔧 Admin Dashboard")
    
    with st.sidebar:
        st.header("Admin Panel")
        if st.button("Logout", key="admin_logout"):
            st.session_state.logged_in = False
            st.session_state.user_data = None
            st.rerun()
    
    st.header("System Information")
    
    # Get all users
    users = st.session_state.db.get_all_users()
    st.subheader("Registered Users")
    st.write(f"Total users: {len(users)}")
    
    for user in users:
        st.write(f"- {user[1]} ({user[2]}) - Created: {user[3]}")
    
    st.markdown("---")
    
    # Login logs
    st.subheader("Recent Login Logs")
    logs = st.session_state.db.get_login_logs(limit=10)
    for log in logs:
        status_emoji = "✅" if log[1] == "success" else "❌"
        st.write(f"{status_emoji} {log[0]} - {log[1]} ({log[3]})")


def main():
    """Main application entry point."""
    if not st.session_state.logged_in:
        login_page()
    else:
        if st.session_state.user_data['role'] == 'admin':
            admin_dashboard()
        else:
            user_dashboard()


if __name__ == "__main__":
    main()
