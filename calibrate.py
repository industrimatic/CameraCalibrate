import cv2
import numpy as np
import glob

PATTERN_SIZE = (11, 8)
RESOLUTION = (1920, 1080)
SQUARE_SIZE = 0.015  # unit: m
CRITERIA = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

image_paths = glob.glob("./imgs/*.png")

points_world = np.zeros((PATTERN_SIZE[0] * PATTERN_SIZE[1], 3), dtype=np.float32)

index = 0
for row in range(PATTERN_SIZE[1]):
    for col in range(PATTERN_SIZE[0]):
        points_world[index, 0] = col * SQUARE_SIZE
        points_world[index, 1] = row * SQUARE_SIZE
        points_world[index, 2] = 0.0

        index += 1

points_world_all = []
points_image_all = []

for image_path in image_paths:

    image = cv2.imread(image_path)
    if image is None:
        raise RuntimeError(f"[error] {image_path} is none")

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ret, corners = cv2.findChessboardCorners(gray, PATTERN_SIZE)
    if not ret:
        raise RuntimeError(f"[error] {image_path} chess borad not detected")

    corners_refined = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), CRITERIA)

    points_world_all.append(points_world.copy())
    points_image_all.append(corners_refined)

rms, K, D, rvecs, tvecs = cv2.calibrateCamera(
    points_world_all, points_image_all, RESOLUTION, None, None
)

np.savez("1920_1080_params.npz", K=K, D=D, rms=rms, resolution=RESOLUTION)

print("RMS:", rms)
print("K:", K)
print("D:", D)
