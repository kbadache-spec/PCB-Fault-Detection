import cv2
import numpy as np
import random
from YOLO_Model import predict


def random_colors(class_num):
    random.seed(class_num)
    return tuple(random.randint(0,255) for _ in range(3))


def reorder_points(pts):
    # Initialize ordered array: [top-left, top-right, bottom-right, bottom-left]
    pts = pts.reshape((4, 2))
    rect = np.zeros((4, 2), dtype="float32")

    s = pts.sum(axis=1)
    rect[0] = pts[np.argmin(s)]  # Top-Left
    rect[2] = pts[np.argmax(s)]  # Bottom-Right

    diff = np.diff(pts, axis=1)
    rect[1] = pts[np.argmin(diff)]  # Top-Right
    rect[3] = pts[np.argmax(diff)]  # Bottom-Left

    return rect


def process(image_path):
    # Load the input image and prepare it for PCB detection.
    img = cv2.imread(image_path)

    HSV_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    PCB_lwr = np.array([42, 51, 49], dtype=np.uint8)
    PCB_hir = np.array([85, 255, 255], dtype=np.uint8)

    # Mask the PCB region based on the color threshold.
    mask = cv2.inRange(HSV_img, PCB_lwr, PCB_hir)
    Img_masked = cv2.bitwise_and(img, img, mask = mask)

    # Detect edges and close gaps to isolate the board contour.
    edged = cv2.Canny(Img_masked, 30, 100)

    k = np.ones((3,3), dtype=np.uint8)
    closed = cv2.morphologyEx(edged, cv2.MORPH_CLOSE, k)

    contours, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)

    # Calculate the perimeter of each contour to find the largest one.
    perimiters = []
    for contour in contours:
        perimiters.append(cv2.arcLength(contour, True))
    if len(perimiters) < 0:
        return "No PCB Detected in Image", None, None

    max_contour = contours[np.argmax(perimiters)]
    max_hull = cv2.convexHull(max_contour)

    perimiter = cv2.arcLength(max_hull, True)
    Four_corners = False
    for epsilon in np.linspace(0.01, 0.1, 20) :
        box = cv2.approxPolyDP(max_hull, epsilon*perimiter, True)
        if len(box) == 4 :
            Four_corners = True
            break
    if not Four_corners:
        return "failed to find corners of PCB", None, None
    ordered_box = reorder_points(box)

    # Warp the detected PCB into a standard view for model inference.
    screen_coords = np.float32([[0,0], [1279, 0], [1279, 719], [0, 719]])
    M = cv2.getPerspectiveTransform(ordered_box, screen_coords)
    img_out = cv2.warpPerspective(img, M, (1280, 720))

    # Run defect detection on the aligned PCB image.
    results = predict(img_out)
    num_predictions = 0
    for result in results :
        class_names = result.names
        for box in result.boxes :
            if box.conf[0] > 0.6 :
                num_predictions += 1
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cls = int(box.cls[0])
                name = class_names[cls]
                name_split = name.split("_")
                if len(name_split) > 1:
                    name = name_split[0] + " " + name_split[1]
                color = random_colors(cls)
                cv2.rectangle(img_out, (x1,y1), (x2,y2), color, thickness = 5, lineType = cv2.LINE_AA)
                blank = np.zeros_like(img_out)
                cv2.putText(blank, text = f"{name}", org = (x1, max(y1-10,20)), fontFace = cv2.FONT_HERSHEY_SIMPLEX, thickness = 2, color = color, fontScale = 1)
                img_out = cv2.add(img_out, blank)

    return None, cv2.cvtColor(img_out, cv2.COLOR_BGR2RGB) , num_predictions
     