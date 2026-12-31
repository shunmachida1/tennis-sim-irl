import cv2
import mediapipe as mp
import time
import tensorflow as tf
import numpy as np
from keypoints import extract_keypoints, create_landmarkers

model_number = 1

model = tf.keras.models.load_model(f"models/action_model{model_number}_best.keras")

pose_landmarker = create_landmarkers()

actions = np.array(['front', 'back', 'idle'])

sequence = []
sentence = []
threshold = 0.4

webcam = cv2.VideoCapture(0)
start_time = time.perf_counter()

while webcam.isOpened():
    success, frame = webcam.read()

    if not success:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data = rgb)
                    
    timestamp = int((time.perf_counter()-start_time) * 1000)
                    
    
    pose_result = pose_landmarker.detect_for_video(
        mp_image, 
        timestamp
    )

    keypoints = extract_keypoints(pose_result)
    sequence.append(keypoints)
    sequence = sequence[-30:]

    if len(sequence) == 30:
        res = model.predict(np.expand_dims(sequence, axis=0), verbose=0)[0]

        for i, action in enumerate(actions):
            confidence = float(res[i])

            cv2.putText(frame, f"{action}: {confidence * 100:.1f}%",
                        (20, 50 + i * 65), cv2.FONT_HERSHEY_SIMPLEX,
                        0.7, (255, 255, 255), 2, cv2.LINE_AA)

            cv2.rectangle(frame, (200, 30 + i * 65),
                        (400, 55 + i * 65), (80, 80, 80), -1)

            cv2.rectangle(frame, (200, 30 + i * 65),
                        (200 + int(200 * confidence), 55 + i * 65),
                        (0, 255, 0), -1)

        prediction = actions[np.argmax(res)]
        confidence = np.max(res)

        if confidence > threshold:
            print(prediction, confidence)


    cv2.imshow("Test", frame)

    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

webcam.release()



    