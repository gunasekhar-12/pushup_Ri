"""
Pose Estimation Engine
Uses MediaPipe Pose and OpenCV for real-time body landmark detection
and joint angle calculations.
"""

import cv2
import mediapipe as mp
import numpy as np


class PoseEstimator:
    """Handles pose detection and landmark extraction using MediaPipe."""
    
    def __init__(self):
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
    def calculate_angle(self, point_a, point_b, point_c):
        """
        Calculate the angle at point B for three points A, B, C.
        
        Args:
            point_a: Upper joint (e.g., shoulder)
            point_b: Pivot joint (e.g., elbow)
            point_c: Lower joint (e.g., wrist)
            
        Returns:
            Angle in degrees
        """
        # Extract coordinates
        ax, ay = point_a[0], point_a[1]
        bx, by = point_b[0], point_b[1]
        cx, cy = point_c[0], point_c[1]
        
        # Calculate angle using arctangent
        radians = np.arctan2(cy - by, cx - bx) - np.arctan2(ay - by, ax - bx)
        angle = np.abs(radians * 180.0 / np.pi)
        
        # Normalize angle to 0-180 range
        if angle > 180.0:
            angle = 360.0 - angle
            
        return angle
    
    def get_landmarks(self, frame):
        """
        Process frame and extract pose landmarks.
        
        Args:
            frame: Input video frame (BGR format)
            
        Returns:
            Tuple of (landmarks, processed_frame)
        """
        # Convert BGR to RGB
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        
        # Process with MediaPipe
        results = self.pose.process(image)
        
        # Convert back to BGR
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
        
        return results.pose_landmarks, image
    
    def extract_coordinates(self, landmarks, landmark_id, frame_width, frame_height):
        """
        Extract pixel coordinates for a specific landmark.
        
        Args:
            landmarks: MediaPipe pose landmarks
            landmark_id: ID of the landmark to extract
            frame_width: Width of the frame
            frame_height: Height of the frame
            
        Returns:
            Tuple of (x, y) pixel coordinates
        """
        if landmarks:
            landmark = landmarks.landmark[landmark_id]
            return (int(landmark.x * frame_width), int(landmark.y * frame_height))
        return None
    
    def draw_landmarks(self, frame, landmarks):
        """
        Draw pose landmarks on the frame.
        
        Args:
            frame: Input frame
            landmarks: MediaPipe pose landmarks
            
        Returns:
            Frame with drawn landmarks
        """
        if landmarks:
            self.mp_drawing.draw_landmarks(
                frame,
                landmarks,
                self.mp_pose.POSE_CONNECTIONS,
                self.mp_drawing.DrawingSpec(color=(245, 117, 66), thickness=2, circle_radius=2),
                self.mp_drawing.DrawingSpec(color=(245, 66, 230), thickness=2, circle_radius=2)
            )
        return frame
    
    def draw_angle_on_frame(self, frame, point, angle, color=(255, 255, 0)):
        """
        Display angle value near a joint.
        
        Args:
            frame: Input frame
            point: (x, y) coordinates where to display
            angle: Angle value to display
            color: Text color (BGR)
        """
        if point:
            cv2.putText(frame, f'{int(angle)}', 
                       point, 
                       cv2.FONT_HERSHEY_SIMPLEX, 
                       0.5, color, 2, cv2.LINE_AA)
        return frame
    
    def draw_line_between_points(self, frame, point1, point2, color=(0, 255, 0), thickness=2):
        """
        Draw a line between two points.
        
        Args:
            frame: Input frame
            point1: First point (x, y)
            point2: Second point (x, y)
            color: Line color (BGR)
            thickness: Line thickness
        """
        if point1 and point2:
            cv2.line(frame, point1, point2, color, thickness)
        return frame
    
    def release(self):
        """Release MediaPipe resources."""
        self.pose.close()
