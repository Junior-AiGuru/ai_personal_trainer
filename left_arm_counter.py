from angle_calculator import AngleCalculator
from angle_smoother import AngleSmoother
import mediapipe as mp

mp_pose = mp.solutions.pose

class LeftArmCounter:
    def __init__(self):
        self.count = 0
        self.stage = None
        self.smoother = AngleSmoother(window_size=7)

    def update(self, landmarks):
        shoulder = [
            landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].x,
            landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER.value].y
        ]
        elbow = [
            landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].x,
            landmarks[mp_pose.PoseLandmark.LEFT_ELBOW.value].y
        ]
        wrist = [
            landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].x,
            landmarks[mp_pose.PoseLandmark.LEFT_WRIST.value].y
        ]

        raw_angle = AngleCalculator.calculate_angle(shoulder, elbow, wrist)
        smooth_angle = self.smoother.smooth(raw_angle)

        if smooth_angle > 120:
            self.stage = "down"

        if smooth_angle < 45 and self.stage == "down":
            self.stage = "up"
            self.count += 1

        return smooth_angle, self.count, elbow
