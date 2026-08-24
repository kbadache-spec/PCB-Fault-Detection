from ultralytics import YOLO
from pathlib import Path

# Load the trained PCB defect model from the same folder as this script.
model_path = None
cwd = script_dir = Path(__file__).resolve().parent
for file in cwd.iterdir():
    if file.name == "PCB_Fault_Detector.pt" :
        model_path = file
if model_path is not None:
    model = YOLO(str(model_path))
else :
    FileNotFoundError("PCB_Fault_Detector.pt not found in current directory")


def predict(img) :
    # Run a single prediction pass on the provided image.
    results = model.predict(img, stream = False)

    return results