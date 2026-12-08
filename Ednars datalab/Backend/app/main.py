from flask import Flask, request, jsonify
from flask_cors import CORS
from database import init_db, get_db
from security import hash_password, check_password

app = Flask(__name__)
CORS(app)
init_db()

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users (name, email, password, q1, a1, q2, a2, q3, a3) VALUES (?,?,?,?,?,?,?,?,?)",
            (data['name'], data['email'], hash_password(data['password']), data['q1'], data['a1'], data['q2'], data['a2'], data['q3'], data['a3']))
        conn.commit()
        return jsonify({"success": True, "message": "Account created! Now login."})
    except:
        return jsonify({"success": False, "message": "Email already exists. Please login."})
    finally:
        conn.close()

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email=?", (data['email'],))
    user = cur.fetchone()
    conn.close()
    if user and check_password(data['password'], user[3]):
        return jsonify({"success": True, "name": user[1]})
    return jsonify({"success": False, "message": "Wrong email or password. Create account first if you don't have one."})

if __name__ == '__main__':
    app.run(debug=True, port=5000)from flask import Flask, request, jsonify
from flask_cors import CORS
from database import init_db, get_db
from security import hash_password, check_password

app = Flask(__name__)
CORS(app)
init_db()

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users (name, email, password, q1, a1, q2, a2, q3, a3) VALUES (?,?,?,?,?,?,?,?,?)",
            (data['name'], data['email'], hash_password(data['password']), data['q1'], data['a1'], data['q2'], data['a2'], data['q3'], data['a3']))
        conn.commit()
        return jsonify({"success": True, "message": "Account created! Now login."})
    except:
        return jsonify({"success": False, "message": "Email already exists. Please login."})
    finally:
        conn.close()

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email=?", (data['email'],))
    user = cur.fetchone()
    conn.close()
    if user and check_password(data['password'], user[3]):
        return jsonify({"success": True, "name": user[1]})
    return jsonify({"success": False, "message": "Wrong email or password. Create account first if you don't have one."})

if __name__ == '__main__':
    app.run(debug=True, port=5000)from flask import Flask, request, jsonify
from flask_cors import CORS
from database import init_db, get_db
from security import hash_password, check_password

app = Flask(__name__)
CORS(app)
init_db()

@app.route('/register', methods=['POST'])
def register():
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users (name, email, password, q1, a1, q2, a2, q3, a3) VALUES (?,?,?,?,?,?,?,?,?)",
            (data['name'], data['email'], hash_password(data['password']), data['q1'], data['a1'], data['q2'], data['a2'], data['q3'], data['a3']))
        conn.commit()
        return jsonify({"success": True, "message": "Account created! Now login."})
    except:
        return jsonify({"success": False, "message": "Email already exists. Please login."})
    finally:
        conn.close()

@app.route('/login', methods=['POST'])
def login():
    data = request.json
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE email=?", (data['email'],))
    user = cur.fetchone()
    conn.close()
    if user and check_password(data['password'], user[3]):
        return jsonify({"success": True, "name": user[1]})
    return jsonify({"success": False, "message": "Wrong email or password. Create account first if you don't have one."})

if __name__ == '__main__':
    app.run(debug=True, port=5000)