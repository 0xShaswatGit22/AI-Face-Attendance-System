import cv2
from deepface import DeepFace
import os
from datetime import datetime

attendance_file = "attendance.csv"

if not os.path.exists(attendance_file):
    with open(attendance_file, "w") as f:
        f.write("Name,Time\n")

cap = cv2.VideoCapture(0)

print("Attendance system running...")

while True:
    ret, frame = cap.read()

    try:
        result = DeepFace.find(
            img_path=frame,
            db_path="dataset",
            enforce_detection=False
        )

        if len(result) > 0:
            identity = result[0].iloc[0]["identity"]
            name = identity.split("/")[-2]

            now = datetime.now().strftime("%H:%M:%S")

            with open(attendance_file, "a") as f:
                f.write(f"{name},{now}\n")

            cv2.putText(frame, name, (30, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1, (0,255,0), 2)

    except:
        pass

    cv2.imshow("Face Attendance", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()