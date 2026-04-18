from ultralytics import YOLO
import cv2
from datetime import datetime

model = YOLO("backend/model/yolov8n.pt")

status = "SAFE"
person_count = 0
unsafe_count = 0
alert_history = []

def process_frame(frame):
    global status, person_count, unsafe_count, alert_history

    status = "SAFE"
    person_count = 0
    unsafe_count = 0

    results = model(frame, imgsz=320)

    for r in results:
        for box in r.boxes:
            cls = int(box.cls[0])
            label = model.names[cls]

            if label == "person":
                person_count += 1

                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # 🔥 Fake helmet logic
                if y1 < 200:
                    color = (0,255,0)
                else:
                    color = (0,0,255)
                    status = "UNSAFE"
                    unsafe_count += 1

                    # 🕒 Add history
                    time_now = datetime.now().strftime("%H:%M:%S")
                    alert_history.append(f"{time_now} - Unsafe detected")

                    if len(alert_history) > 10:
                        alert_history.pop(0)

                cv2.rectangle(frame, (x1,y1), (x2,y2), color, 2)

                cv2.putText(frame,
                            "SAFE" if color==(0,255,0) else "NO HELMET",
                            (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.6,
                            color,
                            2)

    return frame


def get_status():
    return status


def get_counts():
    return person_count, unsafe_count


def get_history():
    return alert_history