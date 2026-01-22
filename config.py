# Configuration File
# System settings for Exercise Monitoring System

# Database Configuration
DATABASE_NAME = "exercise_tracker.db"

# Video Configuration
VIDEO_WIDTH = 640
VIDEO_HEIGHT = 480
VIDEO_FPS = 30

# Pose Estimation Configuration
MIN_DETECTION_CONFIDENCE = 0.5
MIN_TRACKING_CONFIDENCE = 0.5

# Exercise Thresholds
PUSH_UP_THRESHOLDS = {
    "starting_angle": 150,
    "descent_angle_min": 70,
    "descent_angle_max": 150,
    "ascent_angle": 70,
    "debounce_time": 1.0,
    "form_tolerance": 15
}

HAMMER_CURL_THRESHOLDS = {
    "down_angle": 47,
    "up_angle": 155,
    "form_tolerance": 15
}

SQUAT_THRESHOLDS = {
    "up_angle": 160,
    "down_angle_min": 70,
    "down_angle_max": 130,
    "form_tolerance": 10
}

# Feedback Configuration
BEEP_COOLDOWN = 2.0  # seconds
AUDIO_FREQUENCY = 440  # Hz
AUDIO_DURATION = 0.1  # seconds

# UI Configuration
PROGRESS_BAR_TARGET_REPS = 10
DEFAULT_THEME = "light"

# Admin Configuration
MAX_LOGIN_LOGS = 100
SESSION_TIMEOUT = 3600  # seconds

# Export Configuration
EXPORT_FORMAT = "CSV"
EXPORT_DIRECTORY = "exports"
