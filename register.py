import cv2
import os

name = input("Enter student name: ").strip().replace(" ", "_")

folder = f"dataset/{name}"
os.makedirs(folder, exist_ok=True)

cap = cv2.VideoCapture(0)

print("Press 's' to capture image")
print("Press 'q' to quit")

count = 0

while True:
    ret, frame = cap.read()
    cv2.imshow("Register Face", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):
        img_path = f"{folder}/{count}.jpg"
        cv2.imwrite(img_path, frame)
        print("Saved:", img_path)
        count += 1

    if key == ord('q') or count == 10:
        break

cap.release()
cv2.destroyAllWindows()

print("Registration complete!")