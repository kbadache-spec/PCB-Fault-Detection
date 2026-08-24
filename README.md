# PCB Fault Detection

This project is a PCB defect detection application built with Python and a YOLO-based object detection model.

## Overview

The application allows a user to upload an image of a printed circuit board, detect the PCB region in the image, and identify potential defects such as short circuits and mouse bites.

## Files

- `GUI.py` — Tkinter-based user interface for selecting and evaluating PCB images.
- `PCB_Image_processing.py` — Image preprocessing, PCB contour detection, perspective correction, and defect annotation logic.
- `YOLO_Model.py` — Model loading and inference wrapper for the trained YOLO weights.
- `PCB_Fault_Detector.pt` — The trained model weights used for defect detection.
## Libraries Used
- Tkinter
- Pillow
- opencv
- numpy
- pathlib
- ultralytics (YOLO)

required dependencies  can be found in requirements.txt
## Model Training

The notebook used to train the model is included in this project folder and was trained using the PCB defects dataset from Kaggle:

https://www.kaggle.com/datasets/akhatova/pcb-defects

## Model Performance

The model was trained for 120 epochs using Ultralytics YOLO26m on a custom 6-class dataset. Below are the validation metrics evaluated on 208 validation images (875 instances).

### Core Metrics (Epoch 57)

| Metric | Score | Description |
| :--- | :--- | :--- |
| **Precision (P)** | `94.6%` (0.946) | Proportion of correct positive predictions |
| **Recall (R)** | `89.9%` (0.899) | Proportion of actual ground-truth objects detected |
| **mAP@50** | `93.6%` (0.936) | Mean Average Precision at IoU threshold 0.50 |
| **mAP@50-95** | `50.2%` (0.502) | Mean Average Precision averaged across IoU 0.50 to 0.95 |

### Training Highlights & Loss Convergence

* **Peak Accuracy:** Reached peak performance at **Epoch 55** with **95.3% mAP50** and **52.1% mAP50-95**.
* **Box Loss (`box_loss`):** Reduced from `3.353` (Epoch 1) to `1.564` (Epoch 57).
* **Classification Loss (`cls_loss`):** Reduced from `8.419` (Epoch 1) to `0.571` (Epoch 57).

Initial experiments revealed poor generalization to the target PCB images. I investigated the discrepancy between the training data and inference images and subsequently retrained the model using a higher-quality PCB defect dataset, resulting in substantially improved detection performance.
## Usage

1. Open the project directory.
2. Run `GUI.py`.
3. Upload a PCB image.
4. Confirm the image and wait for the model to analyze it.

## Notes

This project was created for prototype and demonstration purposes and is intended for local use.
