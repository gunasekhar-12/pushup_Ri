# Real-Time Exercise Monitoring and Feedback System

A computer vision-based system for real-time exercise monitoring and feedback using pose estimation and MediaPipe.

## Features

- **Real-time Pose Estimation**: Uses MediaPipe Pose for accurate body landmark detection
- **Exercise Support**: Push-ups, Hammer Curls, and Squats
- **Instant Feedback**: Audio and visual alerts for posture correction
- **Automated Counting**: Accurate repetition counting with debounce logic
- **Performance Tracking**: Historical data visualization and progress tracking
- **User Management**: Secure authentication and admin dashboard
- **Data Export**: CSV export for analysis

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

### Default Credentials

**User Account:**
- Username: `user`
- Password: `user123`

**Admin Account:**
- Username: `admin`
- Password: `admin123`

## System Architecture

1. **Pose Estimation Engine**: MediaPipe Pose + OpenCV for landmark detection
2. **Frontend Dashboard**: Streamlit-based web interface
3. **Backend Logic**: Exercise-specific classes with form validation
4. **Database**: SQLite for persistent data storage

## Supported Exercises

### Push-ups
- Tracks elbow angle, torso alignment
- Detects: elbow flaring, neck craning, hip sagging

### Hammer Curls
- Bilateral arm tracking
- Detects: wrist height issues, elbow flaring

### Squats
- Monitors knee and hip angles
- Detects: excessive back curve, knees past toes, insufficient depth

## Performance

- **Accuracy**: >91% across all exercises
- **Latency**: <50ms feedback delay
- **Requirements**: Standard webcam, consumer-grade hardware

## Research Paper

This implementation is based on the research paper:
"Real-Time Exercise Monitoring and Feedback System Using Pose Estimation and Computer Vision"
Published in: International Journal of Scientific Research and Engineering Development, Volume 8 Issue 3, 2025

## License

Educational and Research Purposes
