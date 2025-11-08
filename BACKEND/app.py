from flask import Flask, request, jsonify, make_response
from flask_cors import CORS
from flask_bcrypt import Bcrypt
import jwt
from datetime import datetime, timedelta, timezone

app = Flask(__name__)
CORS(app, supports_credentials=True)  # Enable cookies from frontend
bcrypt = Bcrypt(app)
app.config['SECRET_KEY'] = 'your_secret_key_here'

# Simulated user "database"
users = {}

@app.route('/signup', methods=['POST'])
def signup():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    password = data.get('password')

    # Check if user already exists
    if email in users:
        return jsonify({'message': 'User already exists'}), 400

    # Hash the password
    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')
    print("Hashed password is:",hashed_password)
    # Store user
    users[email] = {
        'username': username,
        'email': email,
        'password': hashed_password
    }
    print("Users details:",users)
    # Generate JWT token
    token = jwt.encode({
        'email': email,
        'exp': datetime.now(timezone.utc) + timedelta(days=1)
    }, app.config['SECRET_KEY'], algorithm='HS256')

    # Set token in cookie
    resp = make_response(jsonify({'message': 'User created successfully'}))
    resp.set_cookie('token', token, httponly=True, samesite='Lax')
    return resp


# ====================== Login Route ======================
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    email = data['email']
    password = data['password']

    user = users.get(email)
    if not user or not bcrypt.check_password_hash(user['password'], password):
        return jsonify({'message': 'Invalid credentials'}), 401

    token = jwt.encode({
        'email': user['email'],
        'exp': datetime.now(timezone.utc) + timedelta(days=1)
    }, app.secret_key, algorithm='HS256')
    print("Token in the logoij route:",token)
    
    resp = make_response(jsonify({'message': 'Login successful'}))
    resp.set_cookie('token', token, httponly=True, samesite='Lax')
    return resp

@app.route('/logout', methods=['POST'])
def logout():
    resp = make_response(jsonify({'message': 'Logged out'}))
    resp.set_cookie('token', '', expires=0)  # Clear cookie
    return resp

from functools import wraps
from flask import request, jsonify, g
import jwt

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = request.cookies.get('token')
        if not token:
            return jsonify({'error': 'Unauthorized, no token found'}), 401
        try:
            decoded = jwt.decode(token, app.config['SECRET_KEY'], algorithms=["HS256"])
            g.user = decoded  # Attach user info to global object
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Invalid token'}), 401
        return f(*args, **kwargs)
    return decorated_function

@app.route('/home-data')
@login_required
def home_data():
    return jsonify({'message': f"Hello {g.user['email']}, welcome to Home!"})

if __name__ == '__main__':
    app.run(debug=True)

