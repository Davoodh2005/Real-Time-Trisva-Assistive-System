from flask import Flask, render_template
import cv2
from ultralytics import YOLO
import pyttsx3

app = Flask(__name__)

model = YOLO("yolov8n.pt")

# Voice engine start
engine = pyttsx3.init()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/detect")
def detect():

    cap = cv2.VideoCapture(0)

    last_object = ""

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        results = model(frame)

        # Object names detect
        for r in results:
            for box in r.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]

                if label != last_object:
                    engine.say(label + " detected")
                    engine.runAndWait()
                    last_object = label

        annotated = results[0].plot()

        cv2.imshow("TRISVA AI Detection", annotated)

        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

    return "Detection Closed"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001,debug=True)