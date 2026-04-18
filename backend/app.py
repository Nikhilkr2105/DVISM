from flask import Flask, Response, send_from_directory
import cv2
import os

app = Flask(__name__)

# video path (Render compatible)
VIDEO_PATH = "assets/demo.mp4"

# open video
cap = cv2.VideoCapture(VIDEO_PATH)


def generate_frames():
    global cap

    while True:
        success, frame = cap.read()

        if not success:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        # encode frame
        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


# 🔥 ROUTES

@app.route('/')
def home():
    return send_from_directory('frontend', 'index.html')


@app.route('/video')
def video():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/style.css')
def style():
    return send_from_directory('frontend', 'style.css')


@app.route('/script.js')
def script():
    return send_from_directory('frontend', 'script.js')


@app.route('/alert.mp3')
def alert():
    return send_from_directory('frontend', 'alert.mp3')


# 🔥 RENDER PORT FIX
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)