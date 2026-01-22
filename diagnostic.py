"""
Diagnostic and Error Handling Script
Tests all components and provides detailed error reports
"""

import sys
import traceback
import os


def test_database():
    """Test database connection and operations."""
    print("\n" + "="*60)
    print("TESTING DATABASE")
    print("="*60)
    
    try:
        from database import DatabaseManager
        
        # Initialize database
        db = DatabaseManager("exercise_tracker.db")
        print("✓ Database initialized successfully")
        
        # Test authentication
        success, user = db.authenticate_user("user", "user123")
        if success:
            print(f"✓ User authentication successful: {user['username']}")
        else:
            print("✗ User authentication failed")
            return False
        
        # Test admin authentication
        success, admin = db.authenticate_user("admin", "admin123")
        if success:
            print(f"✓ Admin authentication successful: {admin['username']}")
        else:
            print("✗ Admin authentication failed")
            return False
        
        # Test saving session
        try:
            db.save_exercise_session(1, "Push-Up", 10, 60.5)
            print("✓ Exercise session saved successfully")
        except Exception as e:
            print(f"✗ Failed to save exercise session: {e}")
            return False
        
        # Test getting history
        try:
            history = db.get_user_history(1)
            print(f"✓ User history retrieved: {len(history)} sessions")
        except Exception as e:
            print(f"✗ Failed to get user history: {e}")
            return False
        
        # Test getting stats
        try:
            stats = db.get_user_stats(1)
            print(f"✓ User stats retrieved: {stats['total_sessions']} sessions")
        except Exception as e:
            print(f"✗ Failed to get user stats: {e}")
            return False
        
        print("\n✓ All database tests passed!")
        return True
        
    except Exception as e:
        print(f"\n✗ Database error: {e}")
        traceback.print_exc()
        return False


def test_pose_engine():
    """Test pose estimation engine."""
    print("\n" + "="*60)
    print("TESTING POSE ENGINE")
    print("="*60)
    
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
        
        print("\n✓ All pose engine tests passed!")
        return True
        
    except Exception as e:
        print(f"\n✗ Pose engine error: {e}")
        traceback.print_exc()
        return False


def test_exercise_detectors():
    """Test exercise detector classes."""
    print("\n" + "="*60)
    print("TESTING EXERCISE DETECTORS")
    print("="*60)
    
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
        
        print("\n✓ All exercise detector tests passed!")
        return True
        
    except Exception as e:
        print(f"\n✗ Exercise detector error: {e}")
        traceback.print_exc()
        return False


def test_feedback_system():
    """Test feedback system."""
    print("\n" + "="*60)
    print("TESTING FEEDBACK SYSTEM")
    print("="*60)
    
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
        
        # Cleanup
        feedback.cleanup()
        print("✓ FeedbackSystem cleanup successful")
        
        print("\n✓ All feedback system tests passed!")
        return True
        
    except Exception as e:
        print(f"\n✗ Feedback system error: {e}")
        traceback.print_exc()
        return False


def test_imports():
    """Test all required imports."""
    print("\n" + "="*60)
    print("TESTING IMPORTS")
    print("="*60)
    
    imports_to_test = {
        "OpenCV": "cv2",
        "MediaPipe": "mediapipe",
        "NumPy": "numpy",
        "Pygame": "pygame",
        "Streamlit": "streamlit",
        "Pandas": "pandas",
        "Plotly": "plotly"
    }
    
    all_passed = True
    for name, module_name in imports_to_test.items():
        try:
            __import__(module_name)
            print(f"✓ {name} ({module_name}) imported successfully")
        except ImportError as e:
            print(f"✗ {name} ({module_name}) import failed: {e}")
            all_passed = False
    
    if all_passed:
        print("\n✓ All imports successful!")
    else:
        print("\n✗ Some imports failed!")
    
    return all_passed


def test_streamlit():
    """Test Streamlit app."""
    print("\n" + "="*60)
    print("TESTING STREAMLIT APP")
    print("="*60)
    
    try:
        import streamlit as st
        print(f"✓ Streamlit version: {st.__version__}")
        print("✓ Streamlit is functional")
        return True
    except Exception as e:
        print(f"✗ Streamlit error: {e}")
        traceback.print_exc()
        return False


def main():
    """Run all tests."""
    print("\n" + "="*70)
    print("EXERCISE MONITORING SYSTEM - DIAGNOSTIC TEST SUITE")
    print("="*70)
    
    results = {
        "Imports": test_imports(),
        "Database": test_database(),
        "Pose Engine": test_pose_engine(),
        "Exercise Detectors": test_exercise_detectors(),
        "Feedback System": test_feedback_system(),
        "Streamlit": test_streamlit()
    }
    
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    
    for test_name, result in results.items():
        status = "✓ PASSED" if result else "✗ FAILED"
        print(f"{test_name:.<40} {status}")
    
    print("="*70)
    
    total = len(results)
    passed = sum(results.values())
    
    print(f"\nTotal Tests: {total}")
    print(f"Passed: {passed}")
    print(f"Failed: {total - passed}")
    print(f"Success Rate: {(passed/total)*100:.1f}%")
    
    if passed == total:
        print("\n✓ ALL TESTS PASSED!")
        print("\nThe application is ready to use.")
        print("Run: streamlit run app_simple.py")
        return 0
    else:
        print("\n✗ SOME TESTS FAILED!")
        print("\nPlease check the errors above and fix any issues.")
        return 1


if __name__ == "__main__":
    try:
        exit_code = main()
        sys.exit(exit_code)
    except Exception as e:
        print(f"\nFatal error: {e}")
        traceback.print_exc()
        sys.exit(1)
