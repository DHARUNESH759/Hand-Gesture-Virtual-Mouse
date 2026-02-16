import cv2
import mediapipe as mp
import pyautogui
import math

# Disable PyAutoGUI failsafe
pyautogui.FAILSAFE = False

# Function to calculate distance between two landmarks
def distance(p1, p2):
    return math.hypot(p2.x - p1.x, p2.y - p1.y)

# Screen size
screen_width, screen_height = pyautogui.size()

# Open webcam
cap = cv2.VideoCapture(0)

# MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        hand = result.multi_hand_landmarks[0]
        mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

        # Move cursor using index finger
        index_finger = hand.landmark[8]
        x = int(index_finger.x * screen_width)
        y = int(index_finger.y * screen_height)
        pyautogui.moveTo(x, y)

        # Click gesture: thumb + index finger
        thumb = hand.landmark[4]
        index = hand.landmark[8]
        dist = distance(thumb, index)

        if dist < 0.06:
            print("CLICK")
            pyautogui.click()
            pyautogui.sleep(0.5)

    cv2.imshow("Virtual Mouse", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
