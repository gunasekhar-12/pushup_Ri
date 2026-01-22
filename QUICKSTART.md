# Quick Start Guide

## Installation

1. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

2. **Run the application:**
```bash
streamlit run app.py
```

3. **Access the application:**
The app will open in your browser at `http://localhost:8501`

## Default Login Credentials

### User Account
- Username: `user`
- Password: `user123`

### Admin Account
- Username: `admin`
- Password: `admin123`

## Features by User Role

### User Features
- ✅ Exercise Selection (Push-ups, Hammer Curls, Squats)
- ✅ Real-time Pose Monitoring with Webcam
- ✅ Instant Form Correction Feedback
- ✅ Automated Rep Counting
- ✅ Workout History Tracking
- ✅ Performance Statistics
- ✅ Data Export to CSV

### Admin Features
- ✅ User Management (Create/Delete Users)
- ✅ Login Logs Monitoring
- ✅ System Statistics Dashboard
- ✅ All User Features

## Exercise Instructions

### Push-Ups
1. Position yourself in plank position
2. Keep your body straight (core engaged)
3. Lower your body by bending elbows
4. Push back up to starting position
5. The system will detect:
   - Elbow angle (for rep counting)
   - Elbow flaring
   - Neck craning
   - Hip sagging

### Hammer Curls
1. Stand with dumbbells at your sides
2. Keep elbows close to your body
3. Curl weights up to shoulder height
4. Lower back down with control
5. The system will detect:
   - Left and right arm separately
   - Wrist height issues
   - Elbow stability

### Squats
1. Stand with feet shoulder-width apart
2. Lower your body by bending knees
3. Keep back straight
4. Return to starting position
5. The system will detect:
   - Squat depth
   - Back curvature
   - Knees over toes

## Performance Metrics

The system provides:
- **Real-time Feedback**: <50ms latency
- **High Accuracy**: >91% across all exercises
- **Visual Overlays**: Joint angles, posture lines, warnings
- **Audio Alerts**: Beeps for form corrections
- **Progress Tracking**: Reps, duration, historical data

## Troubleshooting

### Webcam Issues
- Ensure webcam is connected and not used by another application
- Grant browser/system permissions for webcam access
- Try refreshing the page

### Performance Issues
- Close other applications using webcam
- Ensure good lighting conditions
- Position yourself 3-6 feet from the camera
- Ensure full body is visible in frame

### Database Issues
- The SQLite database is created automatically
- Located at: `exercise_tracker.db`
- To reset: Delete the database file and restart the app

## Data Export

Users can export their workout history:
1. Go to "Workout History" page
2. Click "Export to CSV"
3. File will be saved in the project directory

## System Requirements

- Python 3.8 or higher
- Webcam (built-in or external)
- Modern web browser (Chrome, Firefox, Edge)
- Minimum 4GB RAM
- Processor: Intel i3 or equivalent

## Research Paper Implementation

This system implements the concepts from:
**"Real-Time Exercise Monitoring and Feedback System Using Pose Estimation and Computer Vision"**
Published in IJSRED, Volume 8 Issue 3, 2025

Key implementations:
- MediaPipe Pose for landmark detection (33 body points)
- OpenCV for video processing and visualization
- Joint angle calculation using arctangent method
- Exercise-specific form validation
- Real-time feedback system (audio + visual)
- Streamlit-based user interface
- SQLite database for persistent storage

## Contact & Support

For issues or questions:
- Check the README.md file
- Review the code documentation
- Ensure all dependencies are installed correctly
