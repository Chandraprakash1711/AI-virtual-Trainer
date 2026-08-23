import cv2
import mediapipe as mp
import numpy as np

class AITrainer:
    def __init__(self):
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_pose = mp.solutions.pose
        
        # High confidence for better accuracy
        self.pose = self.mp_pose.Pose(
            min_detection_confidence=0.7, 
            min_tracking_confidence=0.7
        )
        
        # State variables
        self.counter = 0
        self.stage = "down" # or 'up'
        self.feedback = "Get Ready"
        self.progress = 0
        
        # Smoothing (averages last 5 frames to stop jitter)
        self.angle_history = []
        self.smooth_window = 7 

    def calculate_angle(self, a, b, c):
        """ Calculate angle between three points """
        a = np.array(a) 
        b = np.array(b) 
        c = np.array(c) 
        
        radians = np.arctan2(c[1]-b[1], c[0]-b[0]) - np.arctan2(a[1]-b[1], a[0]-b[0])
        angle = np.abs(radians*180.0/np.pi)
        
        if angle > 180.0:
            angle = 360-angle
        return angle

    def get_smooth_angle(self, new_angle):
        """ Smooth out the noisy webcam data """
        self.angle_history.append(new_angle)
        if len(self.angle_history) > self.smooth_window:
            self.angle_history.pop(0)
        return sum(self.angle_history) / len(self.angle_history)

    def process_frame(self, frame, exercise_type):
        image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image.flags.writeable = False
        results = self.pose.process(image)
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        # 1. Safety Check: Is anyone there?
        if not results.pose_landmarks:
            cv2.putText(image, "NO BODY DETECTED", (50, 200), 
                       cv2.FONT_HERSHEY_SIMPLEX, 2, (0,0,255), 3)
            return image

        try:
            landmarks = results.pose_landmarks.landmark
            
            # Variables for logic
            raw_angle = 0
            joint_pos = None # Where to draw the angle text

            # --- BICEP CURL (Left Side) ---
            if exercise_type == "bicep_curl":
                # Points: Shoulder, Elbow, Wrist
                a = [landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
                b = [landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
                c = [landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].y]
                
                raw_angle = self.calculate_angle(a, b, c)
                joint_pos = b
                
                # Logic: Down > 160, Up < 50 (Easier)
                if raw_angle > 160:
                    self.stage = "down"
                    self.feedback = "Curl Up"
                if raw_angle < 50 and self.stage == 'down':
                    self.stage = "up"
                    self.counter += 1
                    self.feedback = "GOOD!"
                
                # Calculate progress for bar (160 -> 30)
                self.progress = np.interp(raw_angle, (50, 160), (100, 0))

            # --- SQUATS (Side View) ---
            elif exercise_type == "squats":
                # Points: Hip, Knee, Ankle
                a = [landmarks[self.mp_pose.PoseLandmark.LEFT_HIP.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_HIP.value].y]
                b = [landmarks[self.mp_pose.PoseLandmark.LEFT_KNEE.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_KNEE.value].y]
                c = [landmarks[self.mp_pose.PoseLandmark.LEFT_ANKLE.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_ANKLE.value].y]
                
                raw_angle = self.calculate_angle(a, b, c)
                joint_pos = b
                
                # Logic: Stand > 160, Squat < 100 (Easier)
                if raw_angle > 160:
                    self.stage = "up"
                    self.feedback = "Go Down"
                if raw_angle < 100 and self.stage == 'up':
                    self.stage = "down"
                    self.counter += 1
                    self.feedback = "GOOD!"
                
                # Progress (170 -> 90)
                self.progress = np.interp(raw_angle, (90, 170), (100, 0))

            # --- PUSHUPS (Side View) ---
            elif exercise_type == "pushups":
                # Points: Shoulder, Elbow, Wrist
                a = [landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
                b = [landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
                c = [landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].y]
                
                raw_angle = self.calculate_angle(a, b, c)
                joint_pos = b
                
                # Logic: Up > 160, Down < 90
                if raw_angle > 160:
                    self.stage = "up"
                    self.feedback = "Go Down"
                if raw_angle < 90 and self.stage == 'up':
                    self.stage = "down"
                    self.counter += 1
                    self.feedback = "GOOD!"
                    
                self.progress = np.interp(raw_angle, (90, 160), (100, 0))
            # --- NEW: SHOULDER PRESS ---
            elif exercise_type == "shoulder_press":
                # Points: Shoulder, Elbow, Wrist
                a = [landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_SHOULDER.value].y]
                b = [landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_ELBOW.value].y]
                c = [landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_WRIST.value].y]
                
                raw_angle = self.calculate_angle(a, b, c)
                joint_pos = b

                # Logic: Up > 160, Down < 90
                if raw_angle > 160:
                    self.stage = "up"
                    self.feedback = "Down"
                if raw_angle < 90 and self.stage == 'up':
                    self.stage = "down"
                    self.counter += 1
                    self.feedback = "GOOD!"
                
                # Progress (90 -> 160)
                self.progress = np.interp(raw_angle, (90, 160), (0, 100))

            # --- NEW: LUNGES ---
            elif exercise_type == "lunges":
                # Points: Hip, Knee, Ankle (Side View)
                a = [landmarks[self.mp_pose.PoseLandmark.LEFT_HIP.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_HIP.value].y]
                b = [landmarks[self.mp_pose.PoseLandmark.LEFT_KNEE.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_KNEE.value].y]
                c = [landmarks[self.mp_pose.PoseLandmark.LEFT_ANKLE.value].x, landmarks[self.mp_pose.PoseLandmark.LEFT_ANKLE.value].y]
                
                raw_angle = self.calculate_angle(a, b, c)
                joint_pos = b

                # Logic: Stand > 160, Lunge < 100
                if raw_angle > 160:
                    self.stage = "up"
                    self.feedback = "Lunge Down"
                if raw_angle < 100 and self.stage == 'up':
                    self.stage = "down"
                    self.counter += 1
                    self.feedback = "GOOD!"

                # Progress (160 -> 100)
                self.progress = np.interp(raw_angle, (100, 160), (100, 0))

            # --- DRAWING UI ---
            
            # 1. Smooth the angle for display
            display_angle = int(self.get_smooth_angle(raw_angle))

            # 2. Draw Skeleton
            self.mp_drawing.draw_landmarks(image, results.pose_landmarks, self.mp_pose.POSE_CONNECTIONS)

            # 3. Draw Angle at Joint
            if joint_pos:
                # Convert normalized coords to pixel coords
                h, w, _ = image.shape
                cx, cy = int(joint_pos[0] * w), int(joint_pos[1] * h)
                cv2.putText(image, str(display_angle), (cx, cy), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2, cv2.LINE_AA)

            # 4. Info Box (Top Left)
            cv2.rectangle(image, (0,0), (250, 120), (0,0,0), -1)
            
            # Rep Count
            cv2.putText(image, str(self.counter), (20, 90), 
                        cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 255, 0), 4)
            cv2.putText(image, "REPS", (25, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 1)

            # Feedback Text
            cv2.putText(image, self.feedback, (15, 150), 
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)

            # 5. Progress Bar (Right Side)
            # Background
            cv2.rectangle(image, (w-40, 100), (w-10, h-100), (50,50,50), -1)
            # Fill
            bar_height = int(np.interp(self.progress, (0, 100), (h-100, 100)))
            color = (0, 255, 0) if self.progress > 90 else (0, 255, 255)
            cv2.rectangle(image, (w-40, bar_height), (w-10, h-100), color, -1)

        except Exception as e:
            pass

        return image