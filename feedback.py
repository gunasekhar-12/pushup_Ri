"""
Feedback System
Provides audio and visual feedback for posture correction.
"""

import pygame
import cv2
import time


class FeedbackSystem:
    """Handles audio and visual feedback for exercise monitoring."""
    
    def __init__(self):
        # Initialize pygame for audio
        try:
            pygame.mixer.init()
            self.audio_enabled = True
        except:
            self.audio_enabled = False
        self.last_beep_time = 0
        self.beep_cooldown = 2.0  # Cooldown between beeps (seconds)
        
        # Create a simple beep sound
        if self.audio_enabled:
            self._create_beep_sound()
        else:
            self.beep_sound = None
    
    def _create_beep_sound(self):
        """Create a simple beep sound using pygame."""
        try:
            # Create a simple beep (440 Hz for 0.1 seconds)
            sample_rate = 22050
            duration = 0.1
            frequency = 440
            
            import numpy as np
            samples = int(sample_rate * duration)
            wave = [int(32767.0 * np.sin(2.0 * np.pi * frequency * t / sample_rate)) 
                   for t in range(samples)]
            
            # Convert to stereo
            stereo_wave = []
            for s in wave:
                stereo_wave.extend([s, s])
            
            sound = pygame.sndarray.make_sound(np.array(stereo_wave, dtype=np.int16))
            self.beep_sound = sound
        except Exception as e:
            print(f"Audio initialization warning: {e}")
            self.beep_sound = None
    
    def play_beep(self):
        """Play a beep sound with cooldown."""
        if not self.audio_enabled or not self.beep_sound:
            return
            
        current_time = time.time()
        if current_time - self.last_beep_time >= self.beep_cooldown:
            if self.beep_sound:
                try:
                    self.beep_sound.play()
                except:
                    pass
            self.last_beep_time = current_time
    
    def show_warning(self, frame, warning_text, position=(50, 250), color=(0, 255, 255)):
        """
        Display warning text on frame.
        
        Args:
            frame: Video frame
            warning_text: Warning message
            position: Text position (x, y)
            color: Text color (BGR)
        """
        # Draw semi-transparent background
        overlay = frame.copy()
        x, y = position
        text_size = cv2.getTextSize(warning_text, cv2.FONT_HERSHEY_SIMPLEX, 0.7, 2)[0]
        
        cv2.rectangle(overlay, 
                     (x - 10, y - text_size[1] - 10),
                     (x + text_size[0] + 10, y + 10),
                     (0, 0, 0), -1)
        
        # Blend
        cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)
        
        # Draw text
        cv2.putText(frame, warning_text, position,
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2, cv2.LINE_AA)
        
        return frame
    
    def show_success_message(self, frame, message, position=(50, 100)):
        """
        Display success message on frame.
        
        Args:
            frame: Video frame
            message: Success message
            position: Text position (x, y)
        """
        cv2.putText(frame, message, position,
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2, cv2.LINE_AA)
        return frame
    
    def draw_progress_bar(self, frame, progress, position=(50, 50), size=(200, 20)):
        """
        Draw a progress bar on the frame.
        
        Args:
            frame: Video frame
            progress: Progress percentage (0-100)
            position: Top-left position (x, y)
            size: Bar size (width, height)
        """
        x, y = position
        width, height = size
        
        # Background
        cv2.rectangle(frame, (x, y), (x + width, y + height), (50, 50, 50), -1)
        
        # Progress fill
        fill_width = int(width * (progress / 100))
        color = (0, 255, 0) if progress >= 50 else (0, 165, 255)
        cv2.rectangle(frame, (x, y), (x + fill_width, y + height), color, -1)
        
        # Border
        cv2.rectangle(frame, (x, y), (x + width, y + height), (255, 255, 255), 2)
        
        # Percentage text
        cv2.putText(frame, f'{int(progress)}%', (x + width + 10, y + 15),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return frame
    
    def draw_gauge(self, frame, value, max_value, position=(500, 100), radius=60):
        """
        Draw a circular gauge meter.
        
        Args:
            frame: Video frame
            value: Current value
            max_value: Maximum value
            position: Center position (x, y)
            radius: Gauge radius
        """
        import math
        
        x, y = position
        
        # Background circle
        cv2.circle(frame, (x, y), radius, (50, 50, 50), -1)
        cv2.circle(frame, (x, y), radius, (255, 255, 255), 2)
        
        # Calculate angle (270 degrees range, starting from bottom)
        percentage = min(value / max_value, 1.0)
        angle = 135 + (270 * percentage)  # Start at 135 degrees (bottom-left)
        
        # Draw arc
        end_angle = int(angle)
        color = (0, 255, 0) if percentage >= 0.7 else (0, 165, 255)
        
        # Draw filled arc
        axes = (radius - 10, radius - 10)
        cv2.ellipse(frame, (x, y), axes, 0, 135, end_angle, color, 10)
        
        # Draw value text
        cv2.putText(frame, str(int(value)), (x - 20, y + 5),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        
        return frame
    
    def draw_rep_counter(self, frame, reps, position=(50, 100)):
        """
        Draw a large repetition counter.
        
        Args:
            frame: Video frame
            reps: Number of reps
            position: Position (x, y)
        """
        # Background circle
        cv2.circle(frame, position, 40, (0, 100, 200), -1)
        cv2.circle(frame, position, 40, (255, 255, 255), 3)
        
        # Rep number
        text_size = cv2.getTextSize(str(reps), cv2.FONT_HERSHEY_SIMPLEX, 1.2, 3)[0]
        text_x = position[0] - text_size[0] // 2
        text_y = position[1] + text_size[1] // 2
        
        cv2.putText(frame, str(reps), (text_x, text_y),
                   cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255, 255, 255), 3)
        
        # Label
        cv2.putText(frame, 'REPS', (position[0] - 25, position[1] + 60),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
        
        return frame
    
    def show_form_feedback(self, frame, warnings):
        """
        Display form correction warnings with audio.
        
        Args:
            frame: Video frame
            warnings: List of warning messages
        """
        if warnings:
            # Play beep for warnings
            self.play_beep()
            
            # Display each warning
            y_offset = 200
            for warning in warnings:
                self.show_warning(frame, f'⚠ {warning}', position=(50, y_offset))
                y_offset += 40
        
        return frame
    
    def cleanup(self):
        """Cleanup resources."""
        if self.audio_enabled:
            try:
                pygame.mixer.quit()
            except:
                pass
