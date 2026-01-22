"""
SYSTEM WORKFLOW DIAGRAM
Real-Time Exercise Monitoring and Feedback System
"""

COMPLETE_WORKFLOW = """

╔════════════════════════════════════════════════════════════════════════════╗
║                    EXERCISE MONITORING SYSTEM WORKFLOW                      ║
╚════════════════════════════════════════════════════════════════════════════╝


┌─────────────────────────────────────────────────────────────────────────────┐
│                              START APPLICATION                              │
│                           streamlit run app.py                              │
└────────────────────────────────┬────────────────────────────────────────────┘
                                 │
                                 ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          LOGIN PAGE (app.py)                                │
│  ┌──────────────────────────────────────────────────────────────────────┐  │
│  │  Username: [          ]     Password: [          ]     [Login]       │  │
│  └──────────────────────────────────────────────────────────────────────┘  │
└─────────────────────────────────┬───────────────────────────────────────────┘
                                 │
              ┌──────────────────┴──────────────────┐
              ▼                                     ▼
    ┌─────────────────┐                  ┌─────────────────┐
    │   Valid Login   │                  │  Invalid Login  │
    │  (database.py)  │                  │  Show Error +   │
    │                 │                  │   Log Attempt   │
    └────────┬────────┘                  └─────────────────┘
             │
    ┌────────┴────────┐
    ▼                 ▼
┌─────────┐      ┌─────────┐
│  User   │      │  Admin  │
│  Role   │      │  Role   │
└────┬────┘      └────┬────┘
     │                │
     │                └──────────────────────────────┐
     │                                               ▼
     │                                ┌──────────────────────────────┐
     │                                │    ADMIN DASHBOARD           │
     │                                │  ┌────────────────────────┐  │
     │                                │  │ User Management        │  │
     │                                │  │ Login Logs             │  │
     │                                │  │ System Statistics      │  │
     │                                │  │ Create/Delete Users    │  │
     │                                │  └────────────────────────┘  │
     │                                └──────────────────────────────┘
     │
     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          USER DASHBOARD (app.py)                            │
│  ┌───────────────┐  ┌─────────────────┐  ┌──────────────────┐             │
│  │   Exercise    │  │  Workout        │  │   Statistics     │             │
│  │   Selection   │  │  History        │  │   Dashboard      │             │
│  └───────┬───────┘  └─────────────────┘  └──────────────────┘             │
└──────────┼──────────────────────────────────────────────────────────────────┘
           │
           ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                       EXERCISE SELECTION PAGE                               │
│   ┌──────────┐      ┌──────────┐      ┌──────────┐                        │
│   │ Push-Up  │      │  Hammer  │      │  Squat   │                        │
│   │  [START] │      │   Curl   │      │ [START]  │                        │
│   └─────┬────┘      │ [START]  │      └─────┬────┘                        │
│         │           └─────┬────┘            │                              │
└─────────┼─────────────────┼─────────────────┼──────────────────────────────┘
          │                 │                 │
          └────────┬────────┴────────┬────────┘
                   ▼                 ▼
         ┌──────────────────────────────────────┐
         │  INITIALIZE EXERCISE COMPONENTS      │
         │  ┌────────────────────────────────┐  │
         │  │ PoseEstimator                  │  │
         │  │ ExerciseDetector (specific)    │  │
         │  │ FeedbackSystem                 │  │
         │  │ Webcam (OpenCV)                │  │
         │  └────────────────────────────────┘  │
         └─────────────────┬────────────────────┘
                           ▼
╔════════════════════════════════════════════════════════════════════════════╗
║                       REAL-TIME MONITORING LOOP                             ║
╠════════════════════════════════════════════════════════════════════════════╣
║                                                                             ║
║  ┌──────────────────────────────────────────────────────────────────┐     ║
║  │ STEP 1: CAPTURE VIDEO FRAME                                      │     ║
║  │   Webcam → OpenCV → 640x480 RGB Frame                            │     ║
║  └────────────────────────────┬─────────────────────────────────────┘     ║
║                                ▼                                            ║
║  ┌──────────────────────────────────────────────────────────────────┐     ║
║  │ STEP 2: POSE DETECTION (pose_engine.py)                          │     ║
║  │   Frame → MediaPipe Pose → 33 Body Landmarks                     │     ║
║  │   - Shoulders, Elbows, Wrists                                    │     ║
║  │   - Hips, Knees, Ankles                                          │     ║
║  │   - Nose, Ears, Eyes                                             │     ║
║  └────────────────────────────┬─────────────────────────────────────┘     ║
║                                ▼                                            ║
║  ┌──────────────────────────────────────────────────────────────────┐     ║
║  │ STEP 3: JOINT ANGLE CALCULATION                                  │     ║
║  │   Landmarks → arctangent formula → Angles                        │     ║
║  │   θ = |arctan2(C.y-B.y, C.x-B.x) - arctan2(A.y-B.y, A.x-B.x)|  │     ║
║  │   Example: Elbow angle = f(shoulder, elbow, wrist)              │     ║
║  └────────────────────────────┬─────────────────────────────────────┘     ║
║                                ▼                                            ║
║  ┌──────────────────────────────────────────────────────────────────┐     ║
║  │ STEP 4: EXERCISE ANALYSIS (exercise_detectors.py)               │     ║
║  │                                                                   │     ║
║  │  IF Push-Up:                                                     │     ║
║  │    • Check elbow angle                                           │     ║
║  │    • Detect stage (Starting/Descent/Ascent)                      │     ║
║  │    • Validate form (elbow flare, neck, hips)                     │     ║
║  │    • Count reps (with debounce)                                  │     ║
║  │                                                                   │     ║
║  │  IF Hammer Curl:                                                 │     ║
║  │    • Track left & right arms separately                          │     ║
║  │    • Check wrist height                                          │     ║
║  │    • Validate elbow stability                                    │     ║
║  │    • Count left/right reps                                       │     ║
║  │                                                                   │     ║
║  │  IF Squat:                                                       │     ║
║  │    • Measure knee angle                                          │     ║
║  │    • Check depth (70-130°)                                       │     ║
║  │    • Validate back alignment                                     │     ║
║  │    • Check knees over toes                                       │     ║
║  └────────────────────────────┬─────────────────────────────────────┘     ║
║                                ▼                                            ║
║  ┌──────────────────────────────────────────────────────────────────┐     ║
║  │ STEP 5: FORM VALIDATION                                          │     ║
║  │   Angles → Compare with Thresholds → Generate Warnings          │     ║
║  │   ⚠ "Keep elbows closer to body"                                │     ║
║  │   ⚠ "Keep back straight"                                        │     ║
║  │   ⚠ "Wrist too high"                                            │     ║
║  └────────────────────────────┬─────────────────────────────────────┘     ║
║                                ▼                                            ║
║  ┌──────────────────────────────────────────────────────────────────┐     ║
║  │ STEP 6: FEEDBACK GENERATION (feedback.py)                       │     ║
║  │                                                                   │     ║
║  │  VISUAL FEEDBACK:                                                │     ║
║  │    • Draw landmarks on frame                                     │     ║
║  │    • Display joint angles                                        │     ║
║  │    • Show rep counter                                            │     ║
║  │    • Draw progress bar                                           │     ║
║  │    • Display warnings (yellow text)                              │     ║
║  │                                                                   │     ║
║  │  AUDIO FEEDBACK:                                                 │     ║
║  │    • Play beep for warnings                                      │     ║
║  │    • 2-second cooldown                                           │     ║
║  └────────────────────────────┬─────────────────────────────────────┘     ║
║                                ▼                                            ║
║  ┌──────────────────────────────────────────────────────────────────┐     ║
║  │ STEP 7: DISPLAY FRAME                                            │     ║
║  │   Annotated Frame → Streamlit → Web Browser                     │     ║
║  │   + Statistics Panel (duration, reps, stage, warnings)          │     ║
║  └────────────────────────────┬─────────────────────────────────────┘     ║
║                                ▼                                            ║
║                      [Continue Loop or Stop?]                              ║
║                                │                                            ║
║          ┌─────────────────────┴─────────────────────┐                     ║
║          ▼                                           ▼                     ║
║    [Continue]                                    [Stop Button]             ║
║     Loop Back                                         │                    ║
╚═════════╧════════════════════════════════════════════╧════════════════════╝
          │
          ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         SESSION COMPLETION                                  │
│  ┌───────────────────────────────────────────────────────────────────────┐ │
│  │ 1. Calculate total duration                                           │ │
│  │ 2. Get final rep count                                                │ │
│  │ 3. Save to database (database.py)                                     │ │
│  │    - user_id, exercise_type, reps, duration, timestamp                │ │
│  │ 4. Release webcam                                                     │ │
│  │ 5. Cleanup resources (pose estimator, feedback system)               │ │
│  │ 6. Display summary message                                            │ │
│  │    "✅ Session completed! X reps in Y seconds"                       │ │
│  └───────────────────────────────────────────────────────────────────────┘ │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                      WORKOUT HISTORY & STATISTICS                           │
│  ┌───────────────────────────────────────────────────────────────────────┐ │
│  │  DATABASE (exercise_tracker.db)                                       │ │
│  │    ↓                                                                  │ │
│  │  Pandas DataFrame                                                     │ │
│  │    ↓                                                                  │ │
│  │  Plotly Visualizations:                                               │ │
│  │    • Bar charts (reps by exercise)                                    │ │
│  │    • Line charts (progress over time)                                 │ │
│  │    • Pie charts (distribution)                                        │ │
│  │    • Data tables                                                      │ │
│  │                                                                        │ │
│  │  Export Options:                                                      │ │
│  │    • CSV download                                                     │ │
│  │    • Historical analysis                                              │ │
│  └───────────────────────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────┘


╔════════════════════════════════════════════════════════════════════════════╗
║                          DATA PERSISTENCE LAYER                             ║
╠════════════════════════════════════════════════════════════════════════════╣
║                                                                             ║
║  SQLite Database (exercise_tracker.db)                                     ║
║                                                                             ║
║  ┌──────────────┐   ┌────────────────────┐   ┌────────────────┐           ║
║  │   users      │   │ exercise_sessions  │   │  login_logs    │           ║
║  ├──────────────┤   ├────────────────────┤   ├────────────────┤           ║
║  │ id           │   │ id                 │   │ id             │           ║
║  │ username     │   │ user_id (FK)       │   │ username       │           ║
║  │ password     │   │ exercise_type      │   │ status         │           ║
║  │ role         │   │ reps               │   │ ip_address     │           ║
║  │ created_at   │   │ duration           │   │ timestamp      │           ║
║  └──────────────┘   │ timestamp          │   └────────────────┘           ║
║                     └────────────────────┘                                 ║
║                                                                             ║
╚════════════════════════════════════════════════════════════════════════════╝


╔════════════════════════════════════════════════════════════════════════════╗
║                           TECHNOLOGY STACK                                  ║
╠════════════════════════════════════════════════════════════════════════════╣
║                                                                             ║
║  Frontend:  Streamlit 1.28.0                                               ║
║  Vision:    OpenCV 4.8.1 + MediaPipe 0.10.7                                ║
║  ML/Math:   NumPy 1.24.3                                                   ║
║  Audio:     Pygame 2.5.2                                                   ║
║  Data:      Pandas 2.0.3                                                   ║
║  Viz:       Plotly 5.17.0                                                  ║
║  Database:  SQLite3 (built-in)                                             ║
║  Language:  Python 3.8+                                                    ║
║                                                                             ║
╚════════════════════════════════════════════════════════════════════════════╝

"""

print(COMPLETE_WORKFLOW)
