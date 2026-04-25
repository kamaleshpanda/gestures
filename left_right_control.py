import mediapipe as mp
import pyautogui
import time
import cv2

#  (prevents corner crash)
pyautogui.FAILSAFE = False

mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils

pose = mp_pose.Pose()

cap = cv2.VideoCapture(1, cv2.CAP_AVFOUNDATION)

last_action_time = 0
cooldown = 0.15

print("Starting in 5 seconds... Click on TextEdit or game window!")
time.sleep(5)

screen_width, screen_height = pyautogui.size()
pyautogui.click(screen_width//2, screen_height//2)

# Force click center of screen (focus)
## pyautogui.click(500, 500)

while True:
    ret, frame = cap.read()
    
    if not ret:
        print("Failed to grab frame")
        break

    frame = cv2.flip(frame, 1)

    # Convert to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # Pose detection
    results = pose.process(rgb)

    # Draw landmarks
    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            frame,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        landmarks = results.pose_landmarks.landmark

        # Get hips
        left_hip = landmarks[23]
        right_hip = landmarks[24]

        # Body center
        body_center = (left_hip.x + right_hip.x) / 2

        #  DEBUG (see values in terminal)
        print("Body center:", round(body_center, 3))

        # Movement detection
        #  More sensitive thresholds
        if body_center < 0.43:
           position = "Left"
        elif body_center > 0.54:
            position = "Right"
        else:
            position = "Center"

        
        print("Position:", position)

        #  KEY CONTROL
        current_time = time.time()

        if current_time - last_action_time > cooldown:
            if position == "Left":
                pyautogui.press("left")
            elif position == "Right":
                pyautogui.press("right")

            last_action_time = current_time

        # Display text
        cv2.putText(frame, position, (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 255, 0), 2)

    # Show window
    cv2.imshow("Pose Control", frame)

    # Exit on 'q'
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()