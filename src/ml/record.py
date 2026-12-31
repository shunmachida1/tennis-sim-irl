# Do not run if already have training files

import mediapipe as mp
import cv2
import time
import numpy as np
import os

from keypoints import extract_keypoints, create_landmarkers

#----------------------Configurations-----------------------

start_time = time.perf_counter()

#Path for data, numpy array
DATA_PATH = os.path.join("MP_Data")

DATA_PATH = "MP_DATA"

actions = np.array(['front', 'back', 'idle'])

#30 videos worth of data
num_sequences = 30

#Videos are going to be 30 frames in length
sequence_length = 30

sequences, labels = [], []

POSE_MODEL = "src/ml/landmarkers/pose_landmarker_full.task"


for action in actions: #Make files for frames
    for sequence in range(num_sequences):
        os.makedirs(
            os.path.join(DATA_PATH, action, str(sequence)),
            exist_ok=True)

pose_landmarker = create_landmarkers()

webcam = cv2.VideoCapture(0)

for action in actions: #Recording Loop
    for sequence in range(num_sequences):
        for frame_num in range(sequence_length):
            success, frame = webcam.read()


            if not success:
                break

            h, w, c = frame.shape

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data = rgb)
                
            timestamp = int((time.perf_counter()-start_time) * 1000)
            

            pose_result = pose_landmarker.detect_for_video(
                mp_image, 
                timestamp
            )


            #Wait Logic
            if frame_num == 0: 
                    cv2.putText(frame, 'STARTING COLLECTION', (450, 580), 
                        cv2.FONT_HERSHEY_SIMPLEX, 3, (0,0, 255), 6, cv2.LINE_AA)

                    cv2.putText(frame, 'Collecting frames for {} Video Number {}'.format(action, sequence), (300, 700), 
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 5, cv2.LINE_AA)
                    # Show to screen                    cv2.imshow('OpenCV Feed', frame)

                    cv2.waitKey(2000)

            else: 
                cv2.putText(frame, 'Collecting frames for {} Video Number {}'.format(action, sequence), (300,700), 
                        cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 5, cv2.LINE_AA)
                
                # Show to screen
                cv2.imshow('OpenCV Feed', frame)


            result_test = extract_keypoints(pose_result)
            npy_path = os.path.join(DATA_PATH, action, str(sequence), str(frame_num))
            np.save(npy_path, result_test)

                
            if cv2.waitKey(10) & 0xFF == ord('q'):
                break
                
webcam.release()
cv2.destroyAllWindows()
