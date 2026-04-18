from flask import Flask, Response, send_file, jsonify
import cv2
import os
from utils.detection import process_frame, get_status, get_counts, get_history

app = Flask(__name__)

MODE = "video"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


@app.route('/set_mode/<mode>')
def set_mode(mode):
    global MODE
    if mode in ["video", "camera"]:
        MODE = mode
    return "OK"


def generate_frames():
    global MODE

    if MODE == "camera":
        cap = cv2.VideoCapture(0)
    else:
        # 🔥 VIDEO PATH FIX (IMPORTANT)
        video_path = os.path.join(BASE_DIR, '..', 'assets', 'demo.mp4')
        cap = cv2.VideoCapture(video_path)

    if not cap.isOpened():
        print("❌ Video not opening")
        return

    while True:
        success, frame = cap.read()

        if not success:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        frame = process_frame(frame)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


# 🔥 HOME ROUTE FIX
@app.route('/')
def home():
    return send_file(os.path.join(BASE_DIR, '..', 'frontend', 'index.html'))


@app.route('/video')
def video():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/status')
def status():
    return jsonify({"status": get_status()})


@app.route('/counts')
def counts():
    total, unsafe = get_counts()
    return jsonify({"total": total, "unsafe": unsafe})


@app.route('/history')
def history():
    return jsonify({"history": get_history()})


# 🔥 STATIC FILE FIX
@app.route('/style.css')
def style():
    return send_file(os.path.join(BASE_DIR, '..', 'frontend', 'style.css'))


@app.route('/script.js')
def script():
    return send_file(os.path.join(BASE_DIR, '..', 'frontend', 'script.js'))


@app.route('/alert.mp3')
def alert_sound():
    return send_file(os.path.join(BASE_DIR, '..', 'frontend', 'alert.mp3'))


# 🔥 RENDER DEPLOY FIX
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)