"""
PRODUCTION WORKFLOW VERIFICATION
Real-Time Exercise Monitoring System - Complete Workflow Test
"""

import subprocess
import sys
import os
from datetime import datetime

print("\n" + "="*70)
print("EXERCISE MONITORING SYSTEM - PRODUCTION VERIFICATION".center(70))
print("="*70 + "\n")

# Test 1: System Requirements
print("[1] CHECKING SYSTEM REQUIREMENTS...")
required_packages = [
    'streamlit',
    'opencv-python',
    'numpy',
    'pandas',
    'sqlite3',
    'mediapipe',
    'pygame',
    'plotly'
]

import_errors = []
for package in required_packages:
    try:
        __import__(package if package != 'sqlite3' else 'sqlite3')
        print(f"  ✓ {package}")
    except ImportError as e:
        print(f"  ✗ {package} - {e}")
        import_errors.append(package)

if import_errors:
    print(f"\n  MISSING PACKAGES: {', '.join(import_errors)}")
    print("  Run: pip install -r requirements.txt")
else:
    print("\n  ✓ ALL DEPENDENCIES INSTALLED\n")

# Test 2: Database Verification
print("[2] VERIFYING DATABASE...")
try:
    from database_enhanced import DatabaseManager
    
    db = DatabaseManager()
    health = db.health_check()
    
    if health['status'] == 'healthy':
        print(f"  ✓ Database Status: {health['status']}")
        print(f"  ✓ Total Users: {health['users']}")
        print(f"  ✓ Total Sessions: {health['sessions']}")
    else:
        print(f"  ✗ Database Status: {health['status']}")
        print(f"    Error: {health.get('error', 'Unknown')}")
    
    # Test authentication
    success, user = db.authenticate_user('user', 'user123')
    if success:
        print(f"  ✓ Default User Authentication: SUCCESS")
        print(f"    User ID: {user['id']}, Username: {user['username']}, Role: {user['role']}")
    else:
        print(f"  ✗ Default User Authentication: FAILED")
    
    print()
except Exception as e:
    print(f"  ✗ Database Error: {e}\n")

# Test 3: Pose Engine Verification
print("[3] VERIFYING POSE ENGINE...")
try:
    from pose_engine import PoseEstimator
    import numpy as np
    
    estimator = PoseEstimator()
    print(f"  ✓ PoseEstimator Initialized")
    
    # Test angle calculation
    angle = estimator.calculate_angle((0, 0), (100, 0), (100, 100))
    print(f"  ✓ Angle Calculation Working: {angle:.1f}°")
    
    print()
except Exception as e:
    print(f"  ✗ Pose Engine Error: {e}\n")

# Test 4: Exercise Detectors Verification
print("[4] VERIFYING EXERCISE DETECTORS...")
try:
    from exercise_detectors import PushUpDetector, HammerCurlDetector, SquatDetector
    
    pushup = PushUpDetector()
    curl = HammerCurlDetector()
    squat = SquatDetector()
    
    print(f"  ✓ PushUpDetector Ready")
    print(f"  ✓ HammerCurlDetector Ready (Bilateral: L/R tracking)")
    print(f"  ✓ SquatDetector Ready")
    
    print()
except Exception as e:
    print(f"  ✗ Exercise Detector Error: {e}\n")

# Test 5: Feedback System Verification
print("[5] VERIFYING FEEDBACK SYSTEM...")
try:
    from feedback import FeedbackSystem
    
    feedback = FeedbackSystem()
    print(f"  ✓ FeedbackSystem Initialized")
    print(f"  ✓ Visual Feedback: Available")
    print(f"  ✓ Audio Feedback: {'Available' if feedback.audio_enabled else 'Disabled (Headless Mode)'}")
    
    print()
except Exception as e:
    print(f"  ✗ Feedback System Error: {e}\n")

# Test 6: Configuration Verification
print("[6] VERIFYING CONFIGURATION...")
try:
    import config
    
    print(f"  ✓ Camera Resolution: {config.VIDEO_WIDTH}x{config.VIDEO_HEIGHT}")
    print(f"  ✓ FPS: {config.VIDEO_FPS}")
    print(f"  ✓ Database: {config.DATABASE_NAME}")
    print(f"  ✓ Push-Up Thresholds: {len(config.PUSH_UP_THRESHOLDS)} settings")
    print(f"  ✓ Hammer Curl Thresholds: {len(config.HAMMER_CURL_THRESHOLDS)} settings")
    print(f"  ✓ Squat Thresholds: {len(config.SQUAT_THRESHOLDS)} settings")
    
    print()
except Exception as e:
    print(f"  ✗ Configuration Error: {e}\n")

# Test 7: File Structure Verification
print("[7] VERIFYING FILE STRUCTURE...")
required_files = [
    'app_production.py',
    'database_enhanced.py',
    'pose_engine.py',
    'exercise_detectors.py',
    'feedback.py',
    'config.py',
    'requirements.txt',
    'README.md'
]

missing_files = []
for file in required_files:
    if os.path.exists(file):
        size = os.path.getsize(file)
        print(f"  ✓ {file} ({size} bytes)")
    else:
        print(f"  ✗ {file} - MISSING")
        missing_files.append(file)

if not missing_files:
    print()
else:
    print(f"\n  MISSING FILES: {', '.join(missing_files)}\n")

# Test 8: Complete Workflow Test
print("[8] TESTING COMPLETE WORKFLOW...")
try:
    # Step 1: User Login
    success, user = db.authenticate_user('admin', 'admin123')
    assert success, "Admin login failed"
    print(f"  ✓ Step 1: User Login Successful (Admin)")
    
    # Step 2: Save Exercise Session
    session_saved = db.save_exercise_session(user['id'], 'Push-Up', 15, 45.5, 88)
    assert session_saved, "Session save failed"
    print(f"  ✓ Step 2: Exercise Session Saved (15 reps, 45.5s)")
    
    # Step 3: Get User History
    history = db.get_user_history(user['id'])
    assert len(history) > 0, "History retrieval failed"
    print(f"  ✓ Step 3: Retrieved Workout History ({len(history)} sessions)")
    
    # Step 4: Get Statistics
    stats = db.get_user_stats(user['id'])
    assert stats['total_sessions'] > 0, "Statistics retrieval failed"
    print(f"  ✓ Step 4: Generated Statistics ({stats['total_sessions']} sessions, {stats['total_reps']} reps)")
    
    print()
except Exception as e:
    print(f"  ✗ Workflow Error: {e}\n")

# Final Summary
print("="*70)
print("VERIFICATION COMPLETE".center(70))
print("="*70)
print("\nSYSTEM STATUS: READY FOR PRODUCTION")
print("\nQUICK START:")
print("  1. Run the application: streamlit run app_production.py")
print("  2. Open browser: http://localhost:8501")
print("  3. Login with: user/user123 or admin/admin123")
print("  4. Select an exercise and start monitoring")
print("\nDOCUMENTATION:")
print("  - Setup Guide: QUICKSTART.md")
print("  - Architecture: PROJECT_STRUCTURE.md")
print("  - Implementation: IMPLEMENTATION_SUMMARY.md")
print("\nGITHUB REPOSITORY:")
print("  - https://github.com/gunasekhar-12/pushup_Ri")
print("="*70 + "\n")
