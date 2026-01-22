"""
Main Streamlit Application
Real-Time Exercise Monitoring and Feedback System
"""

import streamlit as st
import cv2
import time
from datetime import datetime
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from database import DatabaseManager
from pose_engine import PoseEstimator
from exercise_detectors import PushUpDetector, HammerCurlDetector, SquatDetector
from feedback import FeedbackSystem


# Page configuration
st.set_page_config(
    page_title="Exercise Monitor",
    page_icon="💪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_data' not in st.session_state:
    st.session_state.user_data = None
if 'db' not in st.session_state:
    st.session_state.db = DatabaseManager()
if 'exercise_active' not in st.session_state:
    st.session_state.exercise_active = False


def login_page():
    """Display login page."""
    st.title("🏋️ Exercise Monitoring System")
    st.markdown("### Real-Time Pose Estimation & Feedback")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("---")
        st.subheader("Login")
        
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        col_btn1, col_btn2 = st.columns(2)
        
        with col_btn1:
            if st.button("Login", use_container_width=True):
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
        
        st.markdown("---")
        st.info("""
        **Default Credentials:**
        
        User Account:
        - Username: `user`
        - Password: `user123`
        
        Admin Account:
        - Username: `admin`
        - Password: `admin123`
        """)


def run_exercise(exercise_type):
    """Run the selected exercise with real-time monitoring."""
    st.subheader(f"🎯 {exercise_type}")
    
    # Create columns for layout
    col1, col2 = st.columns([2, 1])
    
    with col1:
        video_placeholder = st.empty()
    
    with col2:
        stats_placeholder = st.empty()
        stop_button = st.button("🛑 Stop Exercise", use_container_width=True)
    
    # Initialize components
    pose_estimator = PoseEstimator()
    feedback_system = FeedbackSystem()
    
    # Select detector based on exercise type
    if exercise_type == "Push-Up":
        detector = PushUpDetector()
    elif exercise_type == "Hammer Curl":
        detector = HammerCurlDetector()
    else:  # Squat
        detector = SquatDetector()
    
    # Open webcam
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    start_time = time.time()
    
    try:
        while cap.isOpened() and not stop_button:
            ret, frame = cap.read()
            if not ret:
                st.error("Failed to access webcam")
                break
            
            # Flip frame horizontally for mirror effect
            frame = cv2.flip(frame, 1)
            
            # Get pose landmarks
            landmarks, processed_frame = pose_estimator.get_landmarks(frame)
            
            # Draw landmarks
            if landmarks:
                processed_frame = pose_estimator.draw_landmarks(processed_frame, landmarks)
            
            # Analyze exercise
            processed_frame = detector.analyze(landmarks, processed_frame, pose_estimator)
            
            # Display warnings with audio feedback
            if hasattr(detector, 'warnings') and detector.warnings:
                processed_frame = feedback_system.show_form_feedback(processed_frame, detector.warnings)
            
            # Convert BGR to RGB for Streamlit
            frame_rgb = cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB)
            
            # Display video
            video_placeholder.image(frame_rgb, channels="RGB")
            
            # Display stats
            elapsed_time = time.time() - start_time
            
            # Get rep count based on exercise type
            if exercise_type == "Push-Up":
                reps = detector.counter
            elif exercise_type == "Hammer Curl":
                reps = detector.left_counter + detector.right_counter
            else:  # Squat
                reps = detector.counter
            
            with stats_placeholder.container():
                st.metric("⏱️ Duration", f"{int(elapsed_time)}s")
                st.metric("🔢 Repetitions", reps)
                st.metric("📊 Stage", detector.stage if hasattr(detector, 'stage') else 
                         f"L:{detector.left_stage} R:{detector.right_stage}")
                
                if hasattr(detector, 'warnings') and detector.warnings:
                    st.warning("⚠️ Form Issues Detected!")
                else:
                    st.success("✅ Good Form!")
            
            # Small delay
            time.sleep(0.03)
    
    finally:
        # Save session data
        duration = time.time() - start_time
        if exercise_type == "Push-Up":
            reps = detector.counter
        elif exercise_type == "Hammer Curl":
            reps = detector.left_counter + detector.right_counter
        else:
            reps = detector.counter
        
        st.session_state.db.save_exercise_session(
            st.session_state.user_data['id'],
            exercise_type,
            reps,
            duration
        )
        
        # Cleanup
        cap.release()
        pose_estimator.release()
        feedback_system.cleanup()
        
        st.success(f"✅ Session completed! {reps} reps in {int(duration)} seconds")
        st.session_state.exercise_active = False


def user_dashboard():
    """Display user dashboard."""
    st.title(f"Welcome, {st.session_state.user_data['username']}! 💪")
    
    # Sidebar
    with st.sidebar:
        st.header("Navigation")
        page = st.radio("Go to", ["Exercise Selection", "Workout History", "Statistics"])
        
        st.markdown("---")
        if st.button("Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_data = None
            st.rerun()
    
    if page == "Exercise Selection":
        exercise_selection_page()
    elif page == "Workout History":
        workout_history_page()
    else:
        statistics_page()


def exercise_selection_page():
    """Exercise selection interface."""
    st.header("🎯 Select Your Exercise")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.image("https://via.placeholder.com/300x200/4CAF50/FFFFFF?text=Push-Up", width=300)
        if st.button("Push-Up", key="pushup_btn"):
            st.session_state.exercise_active = True
            run_exercise("Push-Up")
    
    with col2:
        st.image("https://via.placeholder.com/300x200/2196F3/FFFFFF?text=Hammer+Curl", width=300)
        if st.button("Hammer Curl", key="curl_btn"):
            st.session_state.exercise_active = True
            run_exercise("Hammer Curl")
    
    with col3:
        st.image("https://via.placeholder.com/300x200/FF9800/FFFFFF?text=Squat", width=300)
        if st.button("Squat", key="squat_btn"):
            st.session_state.exercise_active = True
            run_exercise("Squat")
    
    st.markdown("---")
    st.info("""
    **Instructions:**
    1. Select an exercise from above
    2. Position yourself in front of the webcam
    3. Ensure your full body is visible
    4. Start exercising - the system will provide real-time feedback
    5. Click 'Stop Exercise' when finished
    """)


def workout_history_page():
    """Display workout history."""
    st.header("📊 Workout History")
    
    user_id = st.session_state.user_data['id']
    history = st.session_state.db.get_user_history(user_id)
    
    if history:
        df = pd.DataFrame(history, columns=['Exercise Type', 'Reps', 'Duration (s)', 'Timestamp'])
        
        # Display data table
        st.dataframe(df, use_container_width=True)
        
        # Export button
        if st.button("📥 Export to CSV"):
            filename = f"workout_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            st.session_state.db.export_user_data_to_csv(user_id, filename)
            st.success(f"Data exported to {filename}")
        
        # Visualizations
        st.subheader("📈 Visual Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Reps by exercise type
            fig1 = px.bar(df, x='Exercise Type', y='Reps', title='Total Reps by Exercise Type')
            st.plotly_chart(fig1, use_container_width=True)
        
        with col2:
            # Duration by exercise type
            fig2 = px.bar(df, x='Exercise Type', y='Duration (s)', title='Total Duration by Exercise Type')
            st.plotly_chart(fig2, use_container_width=True)
        
        # Timeline
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])
        fig3 = px.line(df, x='Timestamp', y='Reps', color='Exercise Type', 
                      title='Reps Over Time', markers=True)
        st.plotly_chart(fig3, use_container_width=True)
    else:
        st.info("No workout history yet. Start exercising to see your progress!")


def statistics_page():
    """Display user statistics."""
    st.header("📊 Your Statistics")
    
    user_id = st.session_state.user_data['id']
    stats = st.session_state.db.get_user_stats(user_id)
    
    # Display summary metrics
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Sessions", stats['total_sessions'])
    
    with col2:
        st.metric("Total Reps", stats['total_reps'])
    
    with col3:
        st.metric("Total Duration", f"{int(stats['total_duration'])}s")
    
    st.markdown("---")
    
    # By exercise breakdown
    if stats['by_exercise']:
        st.subheader("Breakdown by Exercise")
        
        ex_data = []
        for exercise, sessions, reps in stats['by_exercise']:
            ex_data.append({
                'Exercise': exercise,
                'Sessions': sessions,
                'Total Reps': reps
            })
        
        df_ex = pd.DataFrame(ex_data)
        st.dataframe(df_ex, use_container_width=True)
        
        # Pie chart
        fig = px.pie(df_ex, values='Total Reps', names='Exercise', 
                    title='Reps Distribution by Exercise')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No statistics available yet. Start working out!")


def admin_dashboard():
    """Display admin dashboard."""
    st.title("🔧 Admin Dashboard")
    
    with st.sidebar:
        st.header("Admin Panel")
        page = st.radio("Go to", ["User Management", "Login Logs", "System Stats"])
        
        st.markdown("---")
        if st.button("Logout", use_container_width=True):
            st.session_state.logged_in = False
            st.session_state.user_data = None
            st.rerun()
    
    if page == "User Management":
        user_management_page()
    elif page == "Login Logs":
        login_logs_page()
    else:
        system_stats_page()


def user_management_page():
    """User management interface."""
    st.header("👥 User Management")
    
    # Get all users
    users = st.session_state.db.get_all_users()
    
    if users:
        df = pd.DataFrame(users, columns=['ID', 'Username', 'Role', 'Created At'])
        st.dataframe(df)
    
    st.markdown("---")
    st.subheader("Create New User")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        new_username = st.text_input("Username")
    with col2:
        new_password = st.text_input("Password", type="password")
    with col3:
        new_role = st.selectbox("Role", ["user", "admin"])
    
    if st.button("Create User"):
        if new_username and new_password:
            success = st.session_state.db.create_user(new_username, new_password, new_role)
            if success:
                st.success(f"User '{new_username}' created successfully!")
                st.rerun()
            else:
                st.error("Username already exists!")
        else:
            st.warning("Please fill all fields")


def login_logs_page():
    """Display login logs."""
    st.header("🔐 Login Logs")
    
    logs = st.session_state.db.get_login_logs()
    
    if logs:
        df = pd.DataFrame(logs, columns=['Username', 'Status', 'IP Address', 'Timestamp'])
        
        # Filter options
        col1, col2 = st.columns(2)
        with col1:
            status_filter = st.multiselect("Filter by Status", ['success', 'failed'], default=['success', 'failed'])
        
        # Apply filter
        df_filtered = df[df['Status'].isin(status_filter)]
        st.dataframe(df_filtered)
        
        # Visualization
        status_counts = df['Status'].value_counts()
        fig = px.pie(values=status_counts.values, names=status_counts.index, 
                    title='Login Attempts Distribution')
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No login logs available")


def system_stats_page():
    """Display system statistics."""
    st.header("📊 System Statistics")
    
    conn = st.session_state.db.get_connection()
    
    # Total users
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]
    
    # Total sessions
    cursor.execute("SELECT COUNT(*) FROM exercise_sessions")
    total_sessions = cursor.fetchone()[0]
    
    # Total reps
    cursor.execute("SELECT SUM(reps) FROM exercise_sessions")
    total_reps = cursor.fetchone()[0] or 0
    
    conn.close()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Users", total_users)
    with col2:
        st.metric("Total Sessions", total_sessions)
    with col3:
        st.metric("Total Reps", total_reps)
    
    st.markdown("---")
    st.success("✅ System is running smoothly!")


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
