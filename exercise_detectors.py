"""
Exercise-Specific Logic Classes
Implements push-ups, hammer curls, and squats with form validation and rep counting.
"""

import cv2
import time
from pose_engine import PoseEstimator
import mediapipe as mp


class PushUpDetector:
    """Detects and analyzes push-up exercises."""
    
    def __init__(self):
        self.counter = 0
        self.stage = "Starting position"
        self.last_count_time = 0
        self.debounce_time = 1.0  # 1 second debounce
        self.warnings = []
        
    def analyze(self, landmarks, frame, pose_estimator):
        """
        Analyze push-up form and count repetitions.
        
        Args:
            landmarks: MediaPipe pose landmarks
            frame: Video frame
            pose_estimator: PoseEstimator instance
            
        Returns:
            Processed frame with annotations
        """
        if not landmarks:
            return frame
        
        h, w, _ = frame.shape
        self.warnings = []
        
        # Extract key landmarks
        mp_pose = mp.solutions.pose
        shoulder = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_SHOULDER.value, w, h)
        elbow = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_ELBOW.value, w, h)
        wrist = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_WRIST.value, w, h)
        hip = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_HIP.value, w, h)
        nose = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.NOSE.value, w, h)
        
        if all([shoulder, elbow, wrist, hip, nose]):
            # Calculate elbow angle
            elbow_angle = pose_estimator.calculate_angle(shoulder, elbow, wrist)
            
            # Calculate body alignment angles for form checking
            shoulder_hip_angle = abs(shoulder[1] - hip[1])
            neck_angle = abs(nose[1] - shoulder[1])
            
            # Stage detection and rep counting
            current_time = time.time()
            if elbow_angle > 150:
                self.stage = "Starting position"
            elif elbow_angle >= 70 and elbow_angle <= 150 and self.stage == "Starting position":
                self.stage = "Descent"
            elif elbow_angle < 70 and self.stage == "Descent":
                self.stage = "Ascent"
                # Count rep with debounce
                if current_time - self.last_count_time > self.debounce_time:
                    self.counter += 1
                    self.last_count_time = current_time
            
            # Form validation
            # Check for elbow flaring
            shoulder_elbow_hip_angle = pose_estimator.calculate_angle(shoulder, elbow, hip)
            if abs(shoulder_elbow_hip_angle - 90) > 15:
                self.warnings.append("Keep elbows closer to body")
            
            # Check for neck craning
            if neck_angle > 10:
                self.warnings.append("Keep neck neutral")
            
            # Check for hip sagging
            if shoulder_hip_angle > 5:
                self.warnings.append("Keep core tight")
            
            # Draw angles and lines
            pose_estimator.draw_line_between_points(frame, shoulder, elbow, (0, 255, 0), 3)
            pose_estimator.draw_line_between_points(frame, elbow, wrist, (0, 255, 0), 3)
            pose_estimator.draw_angle_on_frame(frame, elbow, elbow_angle)
            
            # Display info on frame
            self._display_info(frame, elbow_angle)
        
        return frame
    
    def _display_info(self, frame, angle):
        """Display exercise info on frame."""
        # Background rectangle
        cv2.rectangle(frame, (0, 0), (400, 150), (245, 117, 16), -1)
        
        # Exercise name
        cv2.putText(frame, 'Exercise: Push-Up', (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Reps
        cv2.putText(frame, f'Reps: {self.counter}', (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Stage
        cv2.putText(frame, f'Stage: {self.stage}', (10, 90),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Angle
        cv2.putText(frame, f'Angle: {int(angle)}', (10, 120),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Warnings
        if self.warnings:
            y_offset = 180
            for warning in self.warnings:
                cv2.putText(frame, f'! {warning}', (10, y_offset),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                y_offset += 30
        
        # Progress bar
        progress = min(100, (self.counter / 10) * 100)  # Assuming target of 10 reps
        cv2.rectangle(frame, (10, 160), (int(10 + progress * 3.8), 175), (0, 255, 0), -1)
    
    def reset(self):
        """Reset counter and stage."""
        self.counter = 0
        self.stage = "Starting position"
        self.warnings = []


class HammerCurlDetector:
    """Detects and analyzes hammer curl exercises."""
    
    def __init__(self):
        self.left_counter = 0
        self.right_counter = 0
        self.left_stage = "Down"
        self.right_stage = "Down"
        self.warnings = []
        
    def analyze(self, landmarks, frame, pose_estimator):
        """Analyze hammer curl form and count repetitions."""
        if not landmarks:
            return frame
        
        h, w, _ = frame.shape
        self.warnings = []
        
        mp_pose = mp.solutions.pose
        
        # Left arm landmarks
        left_shoulder = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_SHOULDER.value, w, h)
        left_elbow = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_ELBOW.value, w, h)
        left_wrist = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_WRIST.value, w, h)
        left_hip = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_HIP.value, w, h)
        
        # Right arm landmarks
        right_shoulder = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.RIGHT_SHOULDER.value, w, h)
        right_elbow = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.RIGHT_ELBOW.value, w, h)
        right_wrist = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.RIGHT_WRIST.value, w, h)
        right_hip = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.RIGHT_HIP.value, w, h)
        
        # Analyze left arm
        if all([left_shoulder, left_elbow, left_wrist, left_hip]):
            left_angle = pose_estimator.calculate_angle(left_shoulder, left_elbow, left_wrist)
            
            # Stage detection and counting
            if left_angle < 47:
                self.left_stage = "Down"
            elif left_angle > 155 and self.left_stage == "Down":
                self.left_stage = "Up"
                self.left_counter += 1
            
            # Form validation - check wrist height
            if left_wrist[1] < left_shoulder[1]:
                self.warnings.append("Left wrist too high")
            
            # Check elbow flaring
            elbow_alignment = pose_estimator.calculate_angle(left_shoulder, left_elbow, left_hip)
            if abs(elbow_alignment - 90) > 15:
                self.warnings.append("Keep left elbow stable")
            
            # Draw visualizations
            pose_estimator.draw_line_between_points(frame, left_shoulder, left_elbow, (0, 255, 0), 3)
            pose_estimator.draw_line_between_points(frame, left_elbow, left_wrist, (0, 255, 0), 3)
            pose_estimator.draw_angle_on_frame(frame, left_elbow, left_angle)
        
        # Analyze right arm
        if all([right_shoulder, right_elbow, right_wrist, right_hip]):
            right_angle = pose_estimator.calculate_angle(right_shoulder, right_elbow, right_wrist)
            
            # Stage detection and counting
            if right_angle < 47:
                self.right_stage = "Down"
            elif right_angle > 155 and self.right_stage == "Down":
                self.right_stage = "Up"
                self.right_counter += 1
            
            # Form validation
            if right_wrist[1] < right_shoulder[1]:
                self.warnings.append("Right wrist too high")
            
            elbow_alignment = pose_estimator.calculate_angle(right_shoulder, right_elbow, right_hip)
            if abs(elbow_alignment - 90) > 15:
                self.warnings.append("Keep right elbow stable")
            
            # Draw visualizations
            pose_estimator.draw_line_between_points(frame, right_shoulder, right_elbow, (0, 255, 0), 3)
            pose_estimator.draw_line_between_points(frame, right_elbow, right_wrist, (0, 255, 0), 3)
            pose_estimator.draw_angle_on_frame(frame, right_elbow, right_angle)
        
        # Display info
        self._display_info(frame, left_angle if left_elbow else 0, right_angle if right_elbow else 0)
        
        return frame
    
    def _display_info(self, frame, left_angle, right_angle):
        """Display exercise info on frame."""
        cv2.rectangle(frame, (0, 0), (450, 180), (245, 117, 16), -1)
        
        cv2.putText(frame, 'Exercise: Hammer Curl', (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f'Left Reps: {self.left_counter}', (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(frame, f'Right Reps: {self.right_counter}', (10, 90),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(frame, f'L Stage: {self.left_stage}', (10, 120),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        cv2.putText(frame, f'R Stage: {self.right_stage}', (10, 150),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        
        # Warnings
        if self.warnings:
            y_offset = 190
            for warning in self.warnings:
                cv2.putText(frame, f'! {warning}', (10, y_offset),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                y_offset += 30
        
        # Progress gauge
        total_reps = self.left_counter + self.right_counter
        progress = min(100, (total_reps / 20) * 100)
        cv2.rectangle(frame, (250, 60), (int(250 + progress * 1.8), 80), (0, 255, 0), -1)
    
    def reset(self):
        """Reset counters and stages."""
        self.left_counter = 0
        self.right_counter = 0
        self.left_stage = "Down"
        self.right_stage = "Down"
        self.warnings = []


class SquatDetector:
    """Detects and analyzes squat exercises."""
    
    def __init__(self):
        self.counter = 0
        self.stage = "Up"
        self.warnings = []
        
    def analyze(self, landmarks, frame, pose_estimator):
        """Analyze squat form and count repetitions."""
        if not landmarks:
            return frame
        
        h, w, _ = frame.shape
        self.warnings = []
        
        mp_pose = mp.solutions.pose
        
        # Extract key landmarks
        hip = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_HIP.value, w, h)
        knee = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_KNEE.value, w, h)
        ankle = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_ANKLE.value, w, h)
        shoulder = pose_estimator.extract_coordinates(landmarks, mp_pose.PoseLandmark.LEFT_SHOULDER.value, w, h)
        
        if all([hip, knee, ankle, shoulder]):
            # Calculate knee angle
            knee_angle = pose_estimator.calculate_angle(hip, knee, ankle)
            
            # Stage detection and counting
            if knee_angle > 160:
                self.stage = "Up"
            elif knee_angle >= 70 and knee_angle <= 130 and self.stage == "Up":
                self.stage = "Down"
                self.counter += 1
            
            # Form validation
            # Check depth
            if knee_angle > 130 and self.stage == "Down":
                self.warnings.append("Go deeper")
            
            # Check if going too low
            if knee_angle < 70:
                self.warnings.append("Too low!")
            
            # Check back curvature
            hip_shoulder_angle = abs(hip[0] - shoulder[0])
            if hip_shoulder_angle > 10:
                self.warnings.append("Keep back straight")
            
            # Check knees over toes
            knee_ankle_alignment = abs(knee[0] - ankle[0])
            if knee_ankle_alignment > 5:
                self.warnings.append("Knees past toes")
            
            # Draw visualizations
            pose_estimator.draw_line_between_points(frame, hip, knee, (0, 255, 0), 3)
            pose_estimator.draw_line_between_points(frame, knee, ankle, (0, 255, 0), 3)
            pose_estimator.draw_angle_on_frame(frame, knee, knee_angle)
            
            # Display info
            self._display_info(frame, knee_angle)
        
        return frame
    
    def _display_info(self, frame, angle):
        """Display exercise info on frame."""
        cv2.rectangle(frame, (0, 0), (400, 150), (245, 117, 16), -1)
        
        cv2.putText(frame, 'Exercise: Squat', (10, 30),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f'Reps: {self.counter}', (10, 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f'Stage: {self.stage}', (10, 90),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, f'Knee Angle: {int(angle)}', (10, 120),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Warnings
        if self.warnings:
            y_offset = 160
            for warning in self.warnings:
                cv2.putText(frame, f'! {warning}', (10, y_offset),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
                y_offset += 30
        
        # Progress indicator
        progress = min(100, (self.counter / 15) * 100)
        cv2.rectangle(frame, (10, 155), (int(10 + progress * 3.8), 170), (0, 255, 0), -1)
    
    def reset(self):
        """Reset counter and stage."""
        self.counter = 0
        self.stage = "Up"
        self.warnings = []
