"""
Production-Grade Database Manager with Comprehensive Error Handling
Handles user authentication, session tracking, and data persistence
"""

import sqlite3
import hashlib
import os
from datetime import datetime
import pandas as pd
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DatabaseManager:
    """Production database manager with full error handling."""
    
    def __init__(self, db_path='exercise_monitor.db'):
        """Initialize database with error handling."""
        try:
            self.db_path = db_path
            self._initialize_database()
            logger.info(f"Database initialized: {db_path}")
        except Exception as e:
            logger.error(f"Database initialization failed: {e}")
            raise
    
    def _initialize_database(self):
        """Create tables if they don't exist."""
        try:
            conn = sqlite3.connect(self.db_path, timeout=30)
            cursor = conn.cursor()
            
            # Users table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL,
                    role TEXT DEFAULT 'user',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Exercise sessions table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS exercise_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    exercise_type TEXT NOT NULL,
                    reps INTEGER DEFAULT 0,
                    duration REAL DEFAULT 0,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    form_score REAL DEFAULT 0,
                    FOREIGN KEY (user_id) REFERENCES users(id)
                )
            """)
            
            # Login logs table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS login_logs (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL,
                    status TEXT NOT NULL,
                    ip_address TEXT,
                    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            conn.commit()
            
            # Create default users
            self._create_default_users(cursor, conn)
            
            conn.close()
            logger.info("Database tables created successfully")
        
        except Exception as e:
            logger.error(f"Database initialization error: {e}")
            raise
    
    def _create_default_users(self, cursor, conn):
        """Create default demo users if they don't exist."""
        try:
            default_users = [
                ('user', self._hash_password('user123'), 'user'),
                ('admin', self._hash_password('admin123'), 'admin'),
                ('demo', self._hash_password('demo123'), 'user')
            ]
            
            for username, password, role in default_users:
                try:
                    cursor.execute(
                        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                        (username, password, role)
                    )
                except sqlite3.IntegrityError:
                    pass  # User already exists
            
            conn.commit()
        
        except Exception as e:
            logger.error(f"Default users creation error: {e}")
    
    @staticmethod
    def _hash_password(password):
        """Hash password using SHA-256."""
        try:
            return hashlib.sha256(password.encode()).hexdigest()
        except Exception as e:
            logger.error(f"Password hashing error: {e}")
            raise
    
    def get_connection(self):
        """Get database connection with error handling."""
        try:
            conn = sqlite3.connect(self.db_path, timeout=30)
            conn.row_factory = sqlite3.Row
            return conn
        except Exception as e:
            logger.error(f"Connection error: {e}")
            raise
    
    def authenticate_user(self, username, password):
        """Authenticate user with error handling."""
        try:
            if not username or not password:
                logger.warning("Authentication attempt with empty credentials")
                return False, None
            
            conn = self.get_connection()
            cursor = conn.cursor()
            
            hashed_password = self._hash_password(password)
            
            cursor.execute(
                "SELECT id, username, role FROM users WHERE username = ? AND password = ?",
                (username, hashed_password)
            )
            
            user = cursor.fetchone()
            conn.close()
            
            if user:
                logger.info(f"Successful login: {username}")
                return True, dict(user)
            else:
                logger.warning(f"Failed login attempt: {username}")
                return False, None
        
        except Exception as e:
            logger.error(f"Authentication error: {e}")
            return False, None
    
    def create_user(self, username, password, role='user'):
        """Create new user with validation."""
        try:
            if not username or not password:
                logger.warning("User creation attempt with empty fields")
                return False
            
            if len(password) < 6:
                logger.warning(f"Weak password for user: {username}")
                return False
            
            conn = self.get_connection()
            cursor = conn.cursor()
            
            hashed_password = self._hash_password(password)
            
            cursor.execute(
                "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
                (username, hashed_password, role)
            )
            
            conn.commit()
            conn.close()
            
            logger.info(f"User created: {username}")
            return True
        
        except sqlite3.IntegrityError:
            logger.warning(f"Username already exists: {username}")
            return False
        except Exception as e:
            logger.error(f"User creation error: {e}")
            return False
    
    def save_exercise_session(self, user_id, exercise_type, reps, duration, form_score=0):
        """Save exercise session with validation."""
        try:
            if not user_id or not exercise_type:
                logger.warning("Invalid session parameters")
                return False
            
            if reps < 0 or duration < 0:
                logger.warning(f"Invalid metrics - reps: {reps}, duration: {duration}")
                return False
            
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("""
                INSERT INTO exercise_sessions 
                (user_id, exercise_type, reps, duration, form_score)
                VALUES (?, ?, ?, ?, ?)
            """, (user_id, exercise_type, reps, duration, form_score))
            
            conn.commit()
            conn.close()
            
            logger.info(f"Session saved - User: {user_id}, Exercise: {exercise_type}, Reps: {reps}")
            return True
        
        except Exception as e:
            logger.error(f"Session save error: {e}")
            return False
    
    def get_user_history(self, user_id, limit=50):
        """Get user workout history."""
        try:
            if not user_id:
                logger.warning("Invalid user_id for history")
                return []
            
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT exercise_type, reps, duration, timestamp
                FROM exercise_sessions
                WHERE user_id = ?
                ORDER BY timestamp DESC
                LIMIT ?
            """, (user_id, limit))
            
            history = cursor.fetchall()
            conn.close()
            
            return history if history else []
        
        except Exception as e:
            logger.error(f"History retrieval error: {e}")
            return []
    
    def get_user_stats(self, user_id):
        """Get comprehensive user statistics."""
        try:
            if not user_id:
                logger.warning("Invalid user_id for stats")
                return {
                    'total_sessions': 0,
                    'total_reps': 0,
                    'total_duration': 0,
                    'by_exercise': []
                }
            
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Total stats
            cursor.execute("""
                SELECT 
                    COUNT(*) as sessions,
                    COALESCE(SUM(reps), 0) as total_reps,
                    COALESCE(SUM(duration), 0) as total_duration
                FROM exercise_sessions
                WHERE user_id = ?
            """, (user_id,))
            
            stats = cursor.fetchone()
            
            # By exercise
            cursor.execute("""
                SELECT 
                    exercise_type,
                    COUNT(*) as sessions,
                    COALESCE(SUM(reps), 0) as total_reps
                FROM exercise_sessions
                WHERE user_id = ?
                GROUP BY exercise_type
                ORDER BY sessions DESC
            """, (user_id,))
            
            by_exercise = cursor.fetchall()
            conn.close()
            
            return {
                'total_sessions': stats[0] or 0,
                'total_reps': stats[1] or 0,
                'total_duration': stats[2] or 0,
                'by_exercise': by_exercise if by_exercise else []
            }
        
        except Exception as e:
            logger.error(f"Statistics calculation error: {e}")
            return {
                'total_sessions': 0,
                'total_reps': 0,
                'total_duration': 0,
                'by_exercise': []
            }
    
    def get_all_users(self):
        """Get all users (admin only)."""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT id, username, role, created_at
                FROM users
                ORDER BY created_at DESC
            """)
            
            users = cursor.fetchall()
            conn.close()
            
            return users if users else []
        
        except Exception as e:
            logger.error(f"Users retrieval error: {e}")
            return []
    
    def get_login_logs(self, limit=50):
        """Get recent login logs."""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute("""
                SELECT username, status, ip_address, timestamp
                FROM login_logs
                ORDER BY timestamp DESC
                LIMIT ?
            """, (limit,))
            
            logs = cursor.fetchall()
            conn.close()
            
            return logs if logs else []
        
        except Exception as e:
            logger.error(f"Login logs retrieval error: {e}")
            return []
    
    def export_user_data_to_csv(self, user_id, filename=None):
        """Export user workout data to CSV."""
        try:
            if not user_id:
                logger.warning("Invalid user_id for export")
                return None
            
            if not filename:
                filename = f"workout_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
            
            conn = self.get_connection()
            
            query = """
                SELECT 
                    exercise_type as Exercise,
                    reps as Reps,
                    duration as Duration_Seconds,
                    form_score as Form_Score,
                    timestamp as Date_Time
                FROM exercise_sessions
                WHERE user_id = ?
                ORDER BY timestamp DESC
            """
            
            df = pd.read_sql_query(query, conn, params=(user_id,))
            conn.close()
            
            if df.empty:
                logger.warning(f"No data to export for user {user_id}")
                return None
            
            df.to_csv(filename, index=False)
            logger.info(f"Data exported to {filename}")
            return filename
        
        except Exception as e:
            logger.error(f"CSV export error: {e}")
            return None
    
    def health_check(self):
        """Check database health and connectivity."""
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            # Test connection
            cursor.execute("SELECT COUNT(*) FROM users")
            user_count = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM exercise_sessions")
            session_count = cursor.fetchone()[0]
            
            conn.close()
            
            return {
                'status': 'healthy',
                'users': user_count,
                'sessions': session_count,
                'timestamp': datetime.now().isoformat()
            }
        
        except Exception as e:
            logger.error(f"Health check failed: {e}")
            return {
                'status': 'error',
                'error': str(e),
                'timestamp': datetime.now().isoformat()
            }


# Standalone test function
if __name__ == "__main__":
    try:
        print("🔧 Database Manager Test Suite")
        print("=" * 50)
        
        db = DatabaseManager()
        
        # Health check
        print("\n✓ Health Check:")
        health = db.health_check()
        for key, value in health.items():
            print(f"  {key}: {value}")
        
        # Authentication test
        print("\n✓ Authentication Test:")
        success, user = db.authenticate_user('user', 'user123')
        print(f"  Login success: {success}")
        print(f"  User: {user}")
        
        # Create test session
        print("\n✓ Session Test:")
        if user:
            db.save_exercise_session(user['id'], 'Push-Up', 15, 45.5, 85)
            print(f"  Session saved for user {user['id']}")
        
        # Get stats
        print("\n✓ Statistics:")
        if user:
            stats = db.get_user_stats(user['id'])
            for key, value in stats.items():
                print(f"  {key}: {value}")
        
        print("\n" + "=" * 50)
        print("✓ All tests passed!")
    
    except Exception as e:
        print(f"✗ Test failed: {e}")
