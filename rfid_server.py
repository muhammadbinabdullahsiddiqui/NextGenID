import serial
from flask import Flask, jsonify
from flask_cors import CORS
import threading
import time

rfid_value = None

# -------------------------
# Manually set Arduino port
# -------------------------
arduino_port = "COM15"  # <-- your Arduino port
# The serial object will be initialized in the background thread
ser = None
# -------------------------
# Background Thread to Read RFID
# -------------------------
def read_rfid():
    global rfid_value, ser
    while True:
        try:
            if ser is None or not ser.is_open:
                print(f"Attempting to connect to Arduino on {arduino_port}...")
                ser = serial.Serial(arduino_port, 9600, timeout=1)
                print("Arduino connected successfully.")
                rfid_value = None # Reset on new connection

            line = ser.readline().decode('utf-8').strip()
            if line:
                # The Arduino sends "Card Detected → UID: 86283B05"
                # We only want the UID part.
                if "UID:" in line:
                    # Split the string at "UID:" and take the second part
                    uid = line.split("UID:")[1].strip()
                    print(f"RFID Scanned: {uid}")
                    rfid_value = uid
        except serial.SerialException as e:
            print(f"Serial Error: {e}. Retrying in 5 seconds...")
            if ser and ser.is_open:
                ser.close()
            ser = None
            rfid_value = None # Clear RFID value on disconnect
            time.sleep(5)

thread = threading.Thread(target=read_rfid)
thread.daemon = True
thread.start()

# -------------------------
# Flask API to Serve RFID
# -------------------------
app = Flask(__name__)
CORS(app) # Enable CORS for all routes

@app.get("/rfid")
def get_rfid():
    global rfid_value
    card_to_send = rfid_value
    if card_to_send:
        rfid_value = None # Clear the value after sending it
    return jsonify({"card": card_to_send})

if __name__ == "__main__":
    app.run(port=5000)
