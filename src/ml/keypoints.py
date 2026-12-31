import numpy as np
import mediapipe as mp


def extract_keypoints(pose_result): #Extract landmarks

    pose = np.zeros(33*4)

    if pose_result.pose_landmarks:
        pose_data = []

        for detected_pose in pose_result.pose_landmarks:
            for res in detected_pose:
                pose_landmarks = np.array([res.x, res.y, res.z, res.visibility])
                pose_data.append(pose_landmarks)

        pose = np.array(pose_data).flatten()

    return pose

def create_landmarkers(): #Create the mediapipe landmarkers
    #Mediapipe Tasks and Options
    Base_Options = mp.tasks.BaseOptions

    Pose_Landmarker = mp.tasks.vision.PoseLandmarker
    Pose_Landmarker_Options = mp.tasks.vision.PoseLandmarkerOptions

    Running_Mode = mp.tasks.vision.RunningMode


    pose_options = Pose_Landmarker_Options(
        base_options = Base_Options(
            model_asset_path = "src/ml/landmarker_tasks/pose_landmarker_full.task"
        ), running_mode = Running_Mode.VIDEO
    )

    return (
        Pose_Landmarker.create_from_options(pose_options)
    )
 