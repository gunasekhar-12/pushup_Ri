"""
Project Documentation
Real-Time Exercise Monitoring and Feedback System
Based on IJSRED Research Paper (Volume 8 Issue 3, 2025)
"""

# PROJECT OVERVIEW
# ================
# This system implements a computer vision-based real-time exercise monitoring
# and feedback platform using MediaPipe Pose estimation and OpenCV.

# SYSTEM ARCHITECTURE
# ===================
#
# 1. POSE ESTIMATION ENGINE (pose_engine.py)
#    - MediaPipe Pose integration for 33 body landmark detection
#    - Joint angle calculation using arctangent method
#    - Real-time video processing with OpenCV
#    - Visualization utilities for landmarks and angles
#
# 2. EXERCISE DETECTORS (exercise_detectors.py)
#    - PushUpDetector: Monitors push-up form and counts reps
#    - HammerCurlDetector: Tracks bilateral arm curls
#    - SquatDetector: Analyzes squat depth and form
#    - Each detector implements:
#      * Stage detection (up/down/descent/ascent)
#      * Repetition counting with debounce logic
#      * Form validation and warning generation
#
# 3. FEEDBACK SYSTEM (feedback.py)
#    - Audio alerts using pygame (beep sounds)
#    - Visual overlays for warnings and corrections
#    - Progress bars and gauge meters
#    - Rep counters and status displays
#
# 4. DATABASE MANAGEMENT (database.py)
#    - SQLite database for persistent storage
#    - User authentication with password hashing
#    - Exercise session tracking
#    - Login logs for security
#    - CSV export functionality
#
# 5. STREAMLIT INTERFACE (app.py)
#    - User authentication (login/logout)
#    - Exercise selection interface
#    - Real-time webcam monitoring
#    - Workout history visualization
#    - Statistics dashboard
#    - Admin panel for user management

# KEY ALGORITHMS
# ==============
#
# 1. JOINT ANGLE CALCULATION
#    For three points A (upper joint), B (pivot), C (lower joint):
#    θ = |arctan2(Cy - By, Cx - Bx) - arctan2(Ay - By, Ax - Bx)| * 180/π
#    
#    Implementation ensures:
#    - Angle normalization to 0-180 range
#    - Orientation independence
#    - High precision with NumPy
#
# 2. REPETITION COUNTING
#    - State machine approach with stages
#    - Threshold-based transitions
#    - Debounce logic to prevent double-counting
#    - Example (Push-up):
#      * Starting: angle > 150°
#      * Descent: 70° ≤ angle ≤ 150°
#      * Ascent: angle < 70°
#      * Rep counted on transition: Descent → Ascent → Starting
#
# 3. FORM VALIDATION
#    Each exercise checks specific form criteria:
#    
#    Push-up:
#    - Elbow flaring: |shoulder-elbow-hip angle - 90°| > 15°
#    - Neck craning: head-shoulder vertical distance > 10px
#    - Hip sagging: shoulder-hip vertical distance > 5px
#    
#    Hammer Curl:
#    - Wrist height: wrist Y < shoulder Y (too high)
#    - Elbow stability: |shoulder-elbow-hip angle - 90°| > 15°
#    
#    Squat:
#    - Depth: knee angle > 130° (insufficient)
#    - Too low: knee angle < 70°
#    - Back curve: |hip X - shoulder X| > 10px
#    - Knees over toes: |knee X - ankle X| > 5px

# MEDIAPIPE LANDMARKS USED
# ========================
# The system uses the following key landmarks (33 total available):
# 
# POSE_LANDMARKS = {
#     0: 'NOSE',
#     11: 'LEFT_SHOULDER', 12: 'RIGHT_SHOULDER',
#     13: 'LEFT_ELBOW', 14: 'RIGHT_ELBOW',
#     15: 'LEFT_WRIST', 16: 'RIGHT_WRIST',
#     23: 'LEFT_HIP', 24: 'RIGHT_HIP',
#     25: 'LEFT_KNEE', 26: 'RIGHT_KNEE',
#     27: 'LEFT_ANKLE', 28: 'RIGHT_ANKLE'
# }

# DATABASE SCHEMA
# ===============
#
# TABLES:
# -------
# 1. users
#    - id (INTEGER PRIMARY KEY)
#    - username (TEXT UNIQUE)
#    - password (TEXT, SHA-256 hashed)
#    - role (TEXT: 'user' or 'admin')
#    - created_at (TIMESTAMP)
#
# 2. exercise_sessions
#    - id (INTEGER PRIMARY KEY)
#    - user_id (INTEGER, FOREIGN KEY)
#    - exercise_type (TEXT)
#    - reps (INTEGER)
#    - duration (REAL, in seconds)
#    - timestamp (TIMESTAMP)
#
# 3. login_logs
#    - id (INTEGER PRIMARY KEY)
#    - username (TEXT)
#    - status (TEXT: 'success' or 'failed')
#    - ip_address (TEXT)
#    - timestamp (TIMESTAMP)

# PERFORMANCE METRICS (from research paper)
# ==========================================
# Exercise      | Accuracy | Feedback Delay
# --------------|----------|---------------
# Push-ups      | 93.2%    | 50ms
# Hammer Curls  | 91.5%    | 45ms
# Squats        | 94.0%    | 48ms

# WORKFLOW
# ========
# 1. User Authentication
#    - Login with credentials
#    - Password verification (SHA-256)
#    - Role-based access (user/admin)
#    - Failed attempts logged
#
# 2. Exercise Selection
#    - Choose from 3 exercises
#    - System initializes appropriate detector
#    - Webcam activated
#
# 3. Real-time Monitoring
#    - Video capture (640x480, 30fps)
#    - MediaPipe pose detection
#    - Landmark extraction (33 points)
#    - Angle calculations
#    - Stage detection
#    - Form validation
#    - Feedback generation (audio + visual)
#    - Rep counting
#
# 4. Session Completion
#    - Stop button or natural end
#    - Data saved to database
#    - Summary displayed
#    - Resources cleaned up
#
# 5. History & Analytics
#    - View past sessions
#    - Visualize progress
#    - Export to CSV
#    - Statistics dashboard

# TECHNICAL SPECIFICATIONS
# =========================
# Language: Python 3.8+
# Framework: Streamlit (web interface)
# Computer Vision: OpenCV 4.8+, MediaPipe 0.10+
# Audio: Pygame 2.5+
# Database: SQLite3
# Visualization: Plotly 5.17+
# Data: Pandas 2.0+, NumPy 1.24+

# FUTURE ENHANCEMENTS (from research paper)
# ==========================================
# 1. Voice Feedback
#    - Text-to-speech integration
#    - Verbal form corrections
#
# 2. Mobile App
#    - iOS/Android versions
#    - Cross-platform sync
#
# 3. Cloud Storage
#    - Remote data backup
#    - Multi-device access
#
# 4. Advanced Occlusion Handling
#    - Handle partial body visibility
#    - Predictive landmark estimation
#
# 5. Gamification
#    - Achievement badges
#    - Leaderboards
#    - Challenge modes
#
# 6. Additional Exercises
#    - Lunges, planks, burpees
#    - Yoga poses
#    - Rehabilitation exercises

# USAGE EXAMPLES
# ==============
#
# Example 1: Running the Application
# ```bash
# pip install -r requirements.txt
# streamlit run app.py
# ```
#
# Example 2: Creating Custom Exercise Detector
# ```python
# from pose_engine import PoseEstimator
# 
# class CustomExerciseDetector:
#     def __init__(self):
#         self.counter = 0
#         self.stage = "neutral"
#     
#     def analyze(self, landmarks, frame, pose_estimator):
#         # Extract landmarks
#         # Calculate angles
#         # Validate form
#         # Count reps
#         # Return annotated frame
#         pass
# ```
#
# Example 3: Database Query
# ```python
# from database import DatabaseManager
# 
# db = DatabaseManager()
# history = db.get_user_history(user_id=1)
# stats = db.get_user_stats(user_id=1)
# ```

# RESEARCH PAPER CITATION
# =======================
# Title: Real-Time Exercise Monitoring and Feedback System Using 
#        Pose Estimation and Computer Vision
# Journal: International Journal of Scientific Research and 
#          Engineering Development (IJSRED)
# Volume: 8, Issue: 3
# Year: 2025
# ISSN: 2581-7175

# LICENSE
# =======
# Educational and Research Purposes

# CONTRIBUTORS
# ============
# Implementation based on research paper methodology
# Developed for educational purposes
