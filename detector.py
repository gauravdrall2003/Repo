import dlib
import cv2
from imutils import face_utils
from core.utils import eye_aspect_ratio, mouth_aspect_ratio
from core.alerts import AlertManager
from core.logger import Logger
from core.config import EYE_AR_THRESH, MOUTH_AR_THRESH, FRAME_CHECK, COOLDOWN_SECONDS, USE_VOICE

# Initialize face detector and facial landmark predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor("models/shape_predictor_68_face_landmarks.dat")

# AlertManager instance
alert_manager = AlertManager(cooldown=COOLDOWN_SECONDS, use_voice=USE_VOICE)

# Logger instance
logger = Logger()

# Get facial landmark indices
(lStart, lEnd) = face_utils.FACIAL_LANDMARKS_68_IDXS["left_eye"]
(rStart, rEnd) = face_utils.FACIAL_LANDMARKS_68_IDXS["right_eye"]
(mStart, mEnd) = face_utils.FACIAL_LANDMARKS_68_IDXS["mouth"]

def detect_drowsiness(frame, blink_count, yawn_count, alert_count):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    subjects = detector(gray, 0)

    for subject in subjects:
        shape = predictor(gray, subject)
        shape = face_utils.shape_to_np(shape)

        # Extract eyes and mouth landmarks
        leftEye = shape[lStart:lEnd]
        rightEye = shape[rStart:rEnd]
        mouth = shape[mStart:mEnd]

        # Calculate EAR and MAR
        leftEAR = eye_aspect_ratio(leftEye)
        rightEAR = eye_aspect_ratio(rightEye)
        ear = (leftEAR + rightEAR) / 2.0

        mar = mouth_aspect_ratio(mouth)

        # Blink detection logic
        if ear < EYE_AR_THRESH:
            blink_count += 1
            if blink_count >= FRAME_CHECK:
                cv2.putText(frame, "DROWSINESS ALERT!", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)
                alert_count += 1
                alert_manager.play_alert("You are feeling drowsy!")

        # Yawn detection logic
        if mar > MOUTH_AR_THRESH:
            yawn_count += 1
            cv2.putText(frame, "YAWNING ALERT!", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)
            alert_manager.play_alert("You are yawning!")

        # Log data every frame
        logger.log(ear, mar, blink_count, yawn_count, alert_count)

    return blink_count, yawn_count, alert_count
