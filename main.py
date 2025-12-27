import mediapipe as mp
import cv2
import pyautogui


# Capture video from the default camera

cap = cv2.VideoCapture(0)

cap.set(3, 1280)

cap.set(4, 720)


# Initialize MediaPipe Hands using the new Tasks API

BaseOptions = mp.tasks.BaseOptions

HandLandmarker = mp.tasks.vision.HandLandmarker

HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions

HandLandmarkerResult = mp.tasks.vision.HandLandmarkerResult

VisionRunningMode = mp.tasks.vision.RunningMode

white = (255, 255, 255)
green = (0, 255, 0)

# Hand landmark connections (pairs of landmark indices to connect)
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),  # Thumb
    (0, 5), (5, 6), (6, 7), (7, 8),  # Index finger
    (0, 9), (9, 10), (10, 11), (11, 12),  # Middle finger
    (0, 13), (13, 14), (14, 15), (15, 16),  # Ring finger
    (0, 17), (17, 18), (18, 19), (19, 20),  # Pinky
    (5, 9), (9, 13), (13, 17)  # Palm
]


# Create hand landmarker options

options = HandLandmarkerOptions(

    base_options=BaseOptions(model_asset_path='hand_landmarker.task'),

    running_mode=VisionRunningMode.IMAGE,

    num_hands=2
)


# Create the hand landmarker

landmarker = HandLandmarker.create_from_options(options)


while True:

    success, img = cap.read()

    img = cv2.flip(img, 1)  # Flip the image horizontally for a mirror effect

    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    

    # Convert to MediaPipe Image and detect hands

    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=imgRGB)

    results = landmarker.detect(mp_image)
    

    # Draw hand landmarks if detected

    if results.hand_landmarks:

        for hand_landmarks in results.hand_landmarks:
            h, w, c = img.shape # Get image dimensions and color channels

            # Get index finger tip position (landmark 8)
            index_finger_tip = hand_landmarks[8]
            index_x = int(index_finger_tip.x * w)
            index_y = int(index_finger_tip.y * h)
            
            # Check if index finger is above the rectangle (y < 260) and within x range (600-680)
            if index_y < 260 and 600 <= index_x <= 680:
                pyautogui.press('space')
                cv2.rectangle(img, (600, 260), (680, 460), (0, 0, 255), cv2.FILLED)  # Red when jumping

            # Draw connections between landmarks
            for connection in HAND_CONNECTIONS:
                start_idx, end_idx = connection
                start = hand_landmarks[start_idx]
                end = hand_landmarks[end_idx]
                start_pos = (int(start.x * w), int(start.y * h))
                end_pos = (int(end.x * w), int(end.y * h))
                cv2.line(img, start_pos, end_pos, white, 2)
            
            # Draw landmark points
            for landmark in hand_landmarks:
                cx, cy = int(landmark.x * w), int(landmark.y * h)
                cv2.circle(img, (cx, cy), 5, green, cv2.FILLED)


    cv2.line(img, (640, 0), (640, 720), white, 2)
    cv2.rectangle(img, (600, 260), (680, 460), (0, 255, 0), cv2.FILLED)

    cv2.imshow("Dino Game", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()

cv2.destroyAllWindows()
