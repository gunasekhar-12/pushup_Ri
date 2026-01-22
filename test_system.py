"""
Test Suite for Exercise Monitoring System
Verifies core functionality and components
"""

import sys
import time

def test_imports():
    """Test all required imports."""
    print("Testing imports...")
    try:
        import cv2
        print("✓ OpenCV imported successfully")
        
        import mediapipe as mp
        print("✓ MediaPipe imported successfully")
        
        import numpy as np
        print("✓ NumPy imported successfully")
        
        import pygame
        print("✓ Pygame imported successfully")
        
        import streamlit as st
        print("✓ Streamlit imported successfully")
        
        import pandas as pd
        print("✓ Pandas imported successfully")
        
        import plotly
        print("✓ Plotly imported successfully")
        
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False


def test_pose_engine():
    """Test pose estimation engine."""
    print("\nTesting Pose Engine...")
    try:
        from pose_engine import PoseEstimator
        
        # Initialize
        pose = PoseEstimator()
        print("✓ PoseEstimator initialized")
        
        # Test angle calculation
        point_a = (100, 100)
        point_b = (150, 150)
        point_c = (200, 150)
        angle = pose.calculate_angle(point_a, point_b, point_c)
        print(f"✓ Angle calculation working: {angle:.2f}°")
        
        # Cleanup
        pose.release()
        print("✓ PoseEstimator cleanup successful")
        
        return True
    except Exception as e:
        print(f"✗ Pose Engine error: {e}")
        return False


def test_exercise_detectors():
    """Test exercise detector classes."""
    print("\nTesting Exercise Detectors...")
    try:
        from exercise_detectors import PushUpDetector, HammerCurlDetector, SquatDetector
        
        # Test Push-up Detector
        pushup = PushUpDetector()
        print(f"✓ PushUpDetector initialized (counter: {pushup.counter})")
        
        # Test Hammer Curl Detector
        curl = HammerCurlDetector()
        print(f"✓ HammerCurlDetector initialized (L:{curl.left_counter} R:{curl.right_counter})")
        
        # Test Squat Detector
        squat = SquatDetector()
        print(f"✓ SquatDetector initialized (counter: {squat.counter})")
        
        # Test reset functions
        pushup.reset()
        curl.reset()
        squat.reset()
        print("✓ All detector reset functions working")
        
        return True
    except Exception as e:
        print(f"✗ Exercise Detector error: {e}")
        return False


def test_database():
    """Test database functionality."""
    print("\nTesting Database...")
    try:
        from database import DatabaseManager
        import os
        
        # Create test database
        test_db = "test_exercise.db"
        db = DatabaseManager(test_db)
        print("✓ Database initialized")
        
        # Test authentication
        success, user = db.authenticate_user("user", "user123")
        if success:
            print(f"✓ User authentication successful: {user['username']}")
        else:
            print("✗ User authentication failed")
            return False
        
        # Test saving session
        db.save_exercise_session(1, "Push-Up", 10, 60.5)
        print("✓ Exercise session saved")
        
        # Test getting history
        history = db.get_user_history(1)
        print(f"✓ User history retrieved: {len(history)} sessions")
        
        # Test getting stats
        stats = db.get_user_stats(1)
        print(f"✓ User stats retrieved: {stats['total_sessions']} sessions")
        
        # Cleanup
        if os.path.exists(test_db):
            os.remove(test_db)
            print("✓ Test database cleaned up")
        
        return True
    except Exception as e:
        print(f"✗ Database error: {e}")
        return False


def test_feedback_system():
    """Test feedback system."""
    print("\nTesting Feedback System...")
    try:
        from feedback import FeedbackSystem
        import numpy as np
        
        feedback = FeedbackSystem()
        print("✓ FeedbackSystem initialized")
        
        # Create dummy frame
        frame = np.zeros((480, 640, 3), dtype=np.uint8)
        
        # Test warning display
        frame = feedback.show_warning(frame, "Test Warning")
        print("✓ Warning display working")
        
        # Test success message
        frame = feedback.show_success_message(frame, "Test Success")
        print("✓ Success message working")
        
        # Test progress bar
        frame = feedback.draw_progress_bar(frame, 50)
        print("✓ Progress bar working")
        
        # Test gauge
        frame = feedback.draw_gauge(frame, 5, 10)
        print("✓ Gauge display working")
        
        # Cleanup
        feedback.cleanup()
        print("✓ FeedbackSystem cleanup successful")
        
        return True
    except Exception as e:
        print(f"✗ Feedback System error: {e}")
        return False


def test_webcam():
    """Test webcam access."""
    print("\nTesting Webcam Access...")
    try:
        import cv2
        
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                h, w, c = frame.shape
                print(f"✓ Webcam accessible: {w}x{h} resolution")
                cap.release()
                return True
            else:
                print("✗ Failed to read from webcam")
                cap.release()
                return False
        else:
            print("✗ Webcam not accessible")
            return False
    except Exception as e:
        print(f"✗ Webcam error: {e}")
        return False


def run_all_tests():
    """Run all tests."""
    print("=" * 60)
    print("EXERCISE MONITORING SYSTEM - TEST SUITE")
    print("=" * 60)
    
    results = {
        "Imports": test_imports(),
        "Pose Engine": test_pose_engine(),
        "Exercise Detectors": test_exercise_detectors(),
        "Database": test_database(),
        "Feedback System": test_feedback_system(),
        "Webcam": test_webcam()
    }
    
    print("\n" + "=" * 60)
    print("TEST RESULTS SUMMARY")
    print("=" * 60)
    
    for test_name, result in results.items():
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"{test_name:.<40} {status}")
    
    print("=" * 60)
    
    total = len(results)
    passed = sum(results.values())
    
    print(f"\nTotal Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")
    print(f"Success Rate: {(passed/total)*100:.1f}%")
    
    if passed == total:
        print("\n✓ ALL TESTS PASSED! System is ready to use.")
        print("\nTo run the application:")
        print("  streamlit run app.py")
    else:
        print("\n✗ Some tests failed. Please check the errors above.")
        print("  Make sure all dependencies are installed:")
        print("  pip install -r requirements.txt")
    
    print("=" * 60)


if __name__ == "__main__":
    run_all_tests()
