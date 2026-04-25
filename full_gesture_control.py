import cv2
import mediapipe as mp
import pyautogui
import time

last_direction_x = "Center"
last_direction_y = "Center"
last_press_time = 0
cooldown = 0.15   # prevents multiple fast key presses

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose
pose = mp_pose.Pose(static_image_mode=False,
                    min_detection_confidence=0.6,
                    min_tracking_confidence=0.6)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(static_image_mode=False,
                       max_num_hands=2,
                       min_detection_confidence=0.6,
                       min_tracking_confidence=0.6)

cap = cv2.VideoCapture(1) # Change to 1 if you have multiple cameras and want to use the second one

# smoothing variables
smooth_mid_x = 0
alpha = 0.7   # smoothing factor
threshold_left = 80
threshold_right = 55  # smaller means more sensitive

base_x = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    
    if base_x == 0:
        base_x = w // 2

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results_pose = pose.process(rgb_frame)
    results_hands = hands.process(rgb_frame)

    position_x = "Center"
    if results_pose.pose_landmarks:
        mp_drawing.draw_landmarks(frame,
                                  results_pose.pose_landmarks,
                                  mp_pose.POSE_CONNECTIONS)

        x1 = results_pose.pose_landmarks.landmark[11].x * w
        y1 = results_pose.pose_landmarks.landmark[11].y * h
        x2 = results_pose.pose_landmarks.landmark[12].x * w
        y2 = results_pose.pose_landmarks.landmark[12].y * h

        mid_x = int((x1 + x2) // 2)
        mid_y = int((y1 + y2) // 2)

        # smoothing
        if smooth_mid_x == 0:
            smooth_mid_x = mid_x
        else:
            smooth_mid_x = int(alpha * mid_x + (1 - alpha) * smooth_mid_x)

        cv2.circle(frame, (smooth_mid_x, mid_y), 10, (0, 255, 0), -1)

        if smooth_mid_x < base_x - threshold_left:
            position_x = "Left"
        elif smooth_mid_x > base_x + threshold_right:
            position_x = "Right"
                
    position_y = "Center"
    if results_hands.multi_hand_landmarks:
        has_left_hand = False
        has_right_hand = False
        
        for hand_landmarks in results_hands.multi_hand_landmarks:
            mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            # Using x-coordinate of the wrist (landmark 0) to figure out which side of the screen it's on
            if hand_landmarks.landmark[0].x < 0.5:
                has_left_hand = True
            else:
                has_right_hand = True
                
        if has_right_hand:
            position_y = "Up"
        elif has_left_hand:
            position_y = "Down"

    current_time = time.time()

    # cooldown control
    if current_time - last_press_time > cooldown:
        action_taken = False
        
        if position_x != last_direction_x:
            if position_x == "Left":
                pyautogui.press("left")
            elif position_x == "Right":
                pyautogui.press("right")
            last_direction_x = position_x
            action_taken = True
            
        if position_y != last_direction_y:
            if position_y == "Up":
                pyautogui.press("up")
            elif position_y == "Down":
                pyautogui.press("down")
            last_direction_y = position_y
            action_taken = True
            
        if action_taken:
            last_press_time = current_time

    display_text = f"X: {position_x} | Hand Action: {position_y}"
    cv2.putText(frame, display_text, (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 0, 0), 2)

    # Draw vertical lines for X boundaries
    cv2.line(frame, (base_x - threshold_left, 0), (base_x - threshold_left, h), (255, 255, 0), 2)
    cv2.line(frame, (base_x + threshold_right, 0), (base_x + threshold_right, h), (255, 255, 0), 2)

    cv2.imshow('Subway Pose Detection', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()