import cv2
from datetime import datetime


def current_time() -> str:
    now = datetime.now()
    current_time = f"{now.hour}_{now.minute}_{now.second}"
    return current_time


camera_number = 1
cap = cv2.VideoCapture(camera_number)

cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter.fourcc(*"MJPG"))
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

if not cap.isOpened():
    raise RuntimeError("Cannot open camera")

while True:
    ret, frame = cap.read()

    if not ret:
        raise RuntimeError("Cannot read camera frame")

    cv2.imshow(f"Camera {camera_number}", frame)

    key = cv2.waitKey(1)
    if key == ord("q"):
        break

    elif key == ord("s"):

        img_path = f"./imgs/{current_time()}.png"
        cv2.imwrite(img_path, frame)
        print(f"[info] {img_path} saved")


print("Camera resolution:", frame.shape)

cap.release()
cv2.destroyAllWindows()
