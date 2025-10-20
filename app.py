from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_socketio import SocketIO
import time
import os

# 嘗試導入GPIO，如果失敗則使用模擬模式
try:
    import RPi.GPIO as GPIO
    GPIO_AVAILABLE = True
except ImportError:
    GPIO_AVAILABLE = False
    print("GPIO not available, running in simulation mode")

app = Flask(__name__, static_folder='frontend/dist', static_url_path='')
CORS(app)  # 啟用CORS支持
socketio = SocketIO(app, cors_allowed_origins='*')

# === GPIO 初始化 ===
if GPIO_AVAILABLE:
    GPIO.setmode(GPIO.BCM)
    SERVO_PIN = 19
    LED_PIN = 18
    
    GPIO.setup(SERVO_PIN, GPIO.OUT)
    GPIO.setup(LED_PIN, GPIO.OUT)
    
    servo = GPIO.PWM(SERVO_PIN, 50)  # 50Hz for SG90
    led = GPIO.PWM(LED_PIN, 1000)    # 1kHz for LED
    servo.start(0)
    led.start(0)
else:
    # 模擬模式
    servo = None
    led = None

def set_servo_angle(angle):
    if not GPIO_AVAILABLE:
        print(f"Simulation: Setting servo angle to {angle}°")
        return
    
    duty = 2 + (angle / 18)
    GPIO.output(SERVO_PIN, True)
    servo.ChangeDutyCycle(duty)
    time.sleep(0.3)
    GPIO.output(SERVO_PIN, False)
    servo.ChangeDutyCycle(0)

@socketio.on('servo:setAngle')
def handle_servo_set_angle(data):
    try:
        angle = float(data.get('angle', 0))
        angle = max(0, min(180, angle))
        set_servo_angle(angle)
        return {'status': 'ok', 'angle': angle}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@socketio.on('led:setBrightness')
def handle_led_set_brightness(data):
    try:
        brightness = float(data.get('brightness', 0))
        brightness = max(0, min(100, brightness))
        if GPIO_AVAILABLE:
            led.ChangeDutyCycle(brightness)
        else:
            print(f"Simulation: Setting LED brightness to {brightness}%")
        return {'status': 'ok', 'brightness': brightness}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@socketio.on('status:get')
def handle_status_get(_data=None):
    try:
        gpio_available = GPIO_AVAILABLE
        servo_configured = False
        led_configured = False
        if GPIO_AVAILABLE:
            try:
                servo_configured = GPIO.gpio_function(SERVO_PIN) == GPIO.OUT
            except Exception:
                servo_configured = False
            try:
                led_configured = GPIO.gpio_function(LED_PIN) == GPIO.OUT
            except Exception:
                led_configured = False
        return {
            'status': 'ok',
            'gpioAvailable': gpio_available,
            'servoPin': 19,
            'ledPin': 18,
            'servoConfigured': servo_configured,
            'ledConfigured': led_configured,
        }
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@socketio.on('connect')
def handle_connect():
    print('Socket.IO client connected')

@socketio.on('disconnect')
def handle_disconnect():
    print('Socket.IO client disconnected')

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/servo', methods=['POST'])
def control_servo():
    try:
        data = request.get_json()
        angle = float(data.get('angle', 0))
        
        # 限制角度範圍
        angle = max(0, min(180, angle))
        
        set_servo_angle(angle)
        return jsonify({'status': 'ok', 'angle': angle})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/led', methods=['POST'])
def control_led():
    try:
        data = request.get_json()
        brightness = float(data.get('brightness', 0))
        
        # 限制亮度範圍
        brightness = max(0, min(100, brightness))
        
        if GPIO_AVAILABLE:
            led.ChangeDutyCycle(brightness)
        else:
            print(f"Simulation: Setting LED brightness to {brightness}%")
            
        return jsonify({'status': 'ok', 'brightness': brightness})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 400

@app.route('/<path:path>')
def static_proxy(path):
    return send_from_directory(app.static_folder, path)

if __name__ == '__main__':
    try:
        socketio.run(app, host='0.0.0.0', port=5000, debug=True)
    except KeyboardInterrupt:
        if GPIO_AVAILABLE:
            servo.stop()
            led.stop()
            GPIO.cleanup()
        print("Server stopped")
