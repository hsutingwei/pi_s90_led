from flask import Flask, request, jsonify, send_from_directory
import RPi.GPIO as GPIO
import time
import os

app = Flask(__name__, static_folder='frontend/dist', static_url_path='')

# === GPIO 初始化 ===
GPIO.setmode(GPIO.BCM)
SERVO_PIN = 19
LED_PIN = 18

GPIO.setup(SERVO_PIN, GPIO.OUT)
GPIO.setup(LED_PIN, GPIO.OUT)

servo = GPIO.PWM(SERVO_PIN, 50)  # 50Hz for SG90
led = GPIO.PWM(LED_PIN, 1000)    # 1kHz for LED
servo.start(0)
led.start(0)

def set_servo_angle(angle):
    duty = 2 + (angle / 18)
    GPIO.output(SERVO_PIN, True)
    servo.ChangeDutyCycle(duty)
    time.sleep(0.3)
    GPIO.output(SERVO_PIN, False)
    servo.ChangeDutyCycle(0)

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/servo', methods=['POST'])
def control_servo():
    data = request.get_json()
    angle = float(data.get('angle', 0))
    set_servo_angle(angle)
    return jsonify({'status': 'ok', 'angle': angle})

@app.route('/led', methods=['POST'])
def control_led():
    data = request.get_json()
    brightness = float(data.get('brightness', 0))
    led.ChangeDutyCycle(brightness)
    return jsonify({'status': 'ok', 'brightness': brightness})

@app.route('/<path:path>')
def static_proxy(path):
    return send_from_directory(app.static_folder, path)

if __name__ == '__main__':
    try:
        app.run(host='0.0.0.0', port=5000, debug=True)
    except KeyboardInterrupt:
        servo.stop()
        led.stop()
        GPIO.cleanup()
