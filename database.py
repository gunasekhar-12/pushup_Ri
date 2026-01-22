"""
Database Management
Handles user authentication, exercise data storage, and admin operations.
"""

import sqlite3
from datetime import datetime
import hashlib
import pandas as pd


class DatabaseManager:
    """Manages all database operations for the exercise monitoring system."""
    
    def __init__(self, db_name="exercise_tracker.db"):
        self.db_name = db_name
        self.init_database()
    
    def get_connection(self):
        """Get database connection."""
        return sqlite3.connect(self.db_name)
    
    def init_database(self):
        """Initialize database with required tables."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Exercise sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS exercise_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                exercise_type TEXT NOT NULL,
                reps INTEGER NOT NULL,
                duration REAL NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Login logs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS login_logs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL,
                status TEXT NOT NULL,
                ip_address TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Insert default users if not exists
        try:
            # Hash passwords
            user_pass = self._hash_password("user123")
            admin_pass = self._hash_password("admin123")
            
            cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                          ("user", user_pass, "user"))
            cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                          ("admin", admin_pass, "admin"))
        except sqlite3.IntegrityError:
            # Users already exist
            pass
        
        conn.commit()
        conn.close()
    
    def _hash_password(self, password):
        """Hash password using SHA-256."""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def authenticate_user(self, username, password):
        """
        Authenticate user credentials.
        
        Args:
            username: Username
            password: Password
            
        Returns:
            Tuple of (success, user_data)
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        hashed_password = self._hash_password(password)
        cursor.execute("SELECT id, username, role FROM users WHERE username = ? AND password = ?",
                      (username, hashed_password))
        user = cursor.fetchone()
        
        # Log login attempt
        status = "success" if user else "failed"
        self.log_login_attempt(username, status)
        
        conn.close()
        
        if user:
            return True, {"id": user[0], "username": user[1], "role": user[2]}
        return False, None
    
    def log_login_attempt(self, username, status, ip_address="localhost"):
        """Log login attempt."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("INSERT INTO login_logs (username, status, ip_address) VALUES (?, ?, ?)",
                      (username, status, ip_address))
        
        conn.commit()
        conn.close()
    
    def save_exercise_session(self, user_id, exercise_type, reps, duration):
        """
        Save exercise session data.
        
        Args:
            user_id: User ID
            exercise_type: Type of exercise (push-up, hammer curl, squat)
            reps: Number of repetitions
            duration: Session duration in seconds
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO exercise_sessions (user_id, exercise_type, reps, duration)
            VALUES (?, ?, ?, ?)
        ''', (user_id, exercise_type, reps, duration))
        
        conn.commit()
        conn.close()
    
    def get_user_history(self, user_id):
        """
        Get exercise history for a user.
        
        Args:
            user_id: User ID
            
        Returns:
            List of exercise sessions
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT exercise_type, reps, duration, timestamp
            FROM exercise_sessions
            WHERE user_id = ?
            ORDER BY timestamp DESC
        ''', (user_id,))
        
        history = cursor.fetchall()
        conn.close()
        
        return history
    
    def get_user_stats(self, user_id):
        """
        Get statistics for a user.
        
        Args:
            user_id: User ID
            
        Returns:
            Dictionary with stats
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Total sessions
        cursor.execute("SELECT COUNT(*) FROM exercise_sessions WHERE user_id = ?", (user_id,))
        total_sessions = cursor.fetchone()[0]
        
        # Total reps
        cursor.execute("SELECT SUM(reps) FROM exercise_sessions WHERE user_id = ?", (user_id,))
        total_reps = cursor.fetchone()[0] or 0
        
        # Total duration
        cursor.execute("SELECT SUM(duration) FROM exercise_sessions WHERE user_id = ?", (user_id,))
        total_duration = cursor.fetchone()[0] or 0
        
        # By exercise type
        cursor.execute('''
            SELECT exercise_type, COUNT(*), SUM(reps)
            FROM exercise_sessions
            WHERE user_id = ?
            GROUP BY exercise_type
        ''', (user_id,))
        by_exercise = cursor.fetchall()
        
        conn.close()
        
        return {
            "total_sessions": total_sessions,
            "total_reps": total_reps,
            "total_duration": total_duration,
            "by_exercise": by_exercise
        }
    
    def get_all_users(self):
        """Get all users (admin function)."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT id, username, role, created_at FROM users")
        users = cursor.fetchall()
        
        conn.close()
        return users
    
    def get_login_logs(self, limit=50):
        """Get recent login logs (admin function)."""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT username, status, ip_address, timestamp
            FROM login_logs
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (limit,))
        
        logs = cursor.fetchall()
        conn.close()
        
        return logs
    
    def export_user_data_to_csv(self, user_id, filename):
        """
        Export user exercise data to CSV.
        
        Args:
            user_id: User ID
            filename: Output CSV filename
        """
        history = self.get_user_history(user_id)
        
        df = pd.DataFrame(history, columns=['Exercise Type', 'Reps', 'Duration (s)', 'Timestamp'])
        df.to_csv(filename, index=False)
        
        return filename
    
    def create_user(self, username, password, role="user"):
        """
        Create a new user (admin function).
        
        Args:
            username: Username
            password: Password
            role: User role (user/admin)
            
        Returns:
            Success status
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            hashed_password = self._hash_password(password)
            cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                          (username, hashed_password, role))
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            conn.close()
            return False
    
    def delete_user(self, user_id):
        """
        Delete a user (admin function).
        
        Args:
            user_id: User ID
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Delete user's sessions first
        cursor.execute("DELETE FROM exercise_sessions WHERE user_id = ?", (user_id,))
        # Delete user
        cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
        
        conn.commit()
        conn.close()
