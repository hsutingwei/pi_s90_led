from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from flask_socketio import SocketIO
from flask import request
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

# === 共享狀態與操作鎖 ===
CURRENT_STATE = {
    'angle': 90.0,
    'brightness': 50.0,
}

# 針對 servo 與 led 分別鎖定
LOCK = {
    'servo': {
        'owner': None,
        'expires_at': 0.0,
    },
    'led': {
        'owner': None,
        'expires_at': 0.0,
    }
}

LOCK_TTL_SECONDS = 2.0

def _now():
    return time.monotonic()

def _lock_active(kind: str) -> bool:
    lock = LOCK.get(kind, {})
    return lock.get('owner') is not None and _now() < lock.get('expires_at', 0.0)

def _try_acquire_or_renew(kind: str, client_id: str) -> bool:
    if kind not in LOCK:
        return False
    lock = LOCK[kind]
    if not _lock_active(kind) or lock['owner'] == client_id:
        lock['owner'] = client_id
        lock['expires_at'] = _now() + LOCK_TTL_SECONDS
        return True
    return False

def _release_if_owner(kind: str, client_id: str):
    if kind in LOCK and LOCK[kind]['owner'] == client_id:
        LOCK[kind]['owner'] = None
        LOCK[kind]['expires_at'] = 0.0

def _broadcast_state():
    socketio.emit('state:update', {
        'angle': CURRENT_STATE['angle'],
        'brightness': CURRENT_STATE['brightness'],
        'lock': {
            'servo': {
                'owner': LOCK['servo']['owner'],
                'active': _lock_active('servo'),
                'expiresAt': LOCK['servo']['expires_at'],
            },
            'led': {
                'owner': LOCK['led']['owner'],
                'active': _lock_active('led'),
                'expiresAt': LOCK['led']['expires_at'],
            }
        }
    })

def _current_state_payload():
    return {
        'angle': CURRENT_STATE['angle'],
        'brightness': CURRENT_STATE['brightness'],
        'lock': {
            'servo': {
                'owner': LOCK['servo']['owner'],
                'active': _lock_active('servo'),
                'expiresAt': LOCK['servo']['expires_at'],
            },
            'led': {
                'owner': LOCK['led']['owner'],
                'active': _lock_active('led'),
                'expiresAt': LOCK['led']['expires_at'],
            }
        }
    }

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
        client_id = str(data.get('clientId') or '')
        if not _try_acquire_or_renew('servo', client_id):
            return {'status': 'locked', 'lockedBy': LOCK['servo']['owner'], 'kind': 'servo'}
        angle = max(0, min(180, angle))
        set_servo_angle(angle)
        CURRENT_STATE['angle'] = angle
        _broadcast_state()
        return {'status': 'ok', 'angle': angle}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@socketio.on('led:setBrightness')
def handle_led_set_brightness(data):
    try:
        brightness = float(data.get('brightness', 0))
        client_id = str(data.get('clientId') or '')
        if not _try_acquire_or_renew('led', client_id):
            return {'status': 'locked', 'lockedBy': LOCK['led']['owner'], 'kind': 'led'}
        brightness = max(0, min(100, brightness))
        if GPIO_AVAILABLE:
            led.ChangeDutyCycle(brightness)
        else:
            print(f"Simulation: Setting LED brightness to {brightness}%")
        CURRENT_STATE['brightness'] = brightness
        _broadcast_state()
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
        state = {
            'status': 'ok',
            'gpioAvailable': gpio_available,
            'servoPin': 19,
            'ledPin': 18,
            'servoConfigured': servo_configured,
            'ledConfigured': led_configured,
            'angle': CURRENT_STATE['angle'],
            'brightness': CURRENT_STATE['brightness'],
            'lock': {
                'servo': {
                    'owner': LOCK['servo']['owner'],
                    'active': _lock_active('servo'),
                    'expiresAt': LOCK['servo']['expires_at'],
                },
                'led': {
                    'owner': LOCK['led']['owner'],
                    'active': _lock_active('led'),
                    'expiresAt': LOCK['led']['expires_at'],
                }
            }
        }
        return state
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@socketio.on('lock:release')
def handle_lock_release(data):
    try:
        client_id = str(data.get('clientId') or '')
        kind = str(data.get('kind') or '')  # 'servo' or 'led'
        if kind in ('servo', 'led'):
            _release_if_owner(kind, client_id)
        _broadcast_state()
        return {'status': 'ok'}
    except Exception as e:
        return {'status': 'error', 'message': str(e)}

@socketio.on('connect')
def handle_connect():
    print('Socket.IO client connected')
    try:
        socketio.emit('state:update', _current_state_payload(), to=request.sid)
    except Exception:
        pass

@socketio.on('disconnect')
def handle_disconnect():
    print('Socket.IO client disconnected')

# 背景任務：當鎖狀態變化時廣播
def _lock_watcher():
    last_servo = _lock_active('servo')
    last_led = _lock_active('led')
    while True:
        time.sleep(0.5)
        cur_servo = _lock_active('servo')
        cur_led = _lock_active('led')
        if cur_servo != last_servo or cur_led != last_led:
            last_servo, last_led = cur_servo, cur_led
            _broadcast_state()

socketio.start_background_task(_lock_watcher)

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
