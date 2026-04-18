from flask import Flask, send_from_directory

app = Flask(__name__)

# 🔥 HOME ROUTE (MOST IMPORTANT)
@app.route('/')
def home():
    return send_from_directory('frontend', 'index.html')

# 🔥 VIDEO ROUTE (LIGHTWEIGHT)
@app.route('/video')
def video():
    return send_from_directory('assets', 'demo.mp4')

# 🔥 STATIC FILES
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
import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)