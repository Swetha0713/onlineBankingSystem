from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('users.db')
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, balance REAL)')
    conn.execute('INSERT OR IGNORE INTO users (username, balance) VALUES ("user1", 1000)')
    conn.commit()
    conn.close()

@app.route('/balance', methods=['GET'])
def get_balance():
    username = request.args.get('username')
    conn = sqlite3.connect('users.db')
    balance = conn.execute('SELECT balance FROM users WHERE username=?', (username,)).fetchone()
    conn.close()
    return jsonify({'balance': balance[0] if balance else 0})

@app.route('/transfer', methods=['POST'])
def transfer():
    data = request.json
    from_user = data['from_user']
    to_user = data['to_user']
    amount = data['amount']
    conn = sqlite3.connect('users.db')
    # Simple transfer logic (no real validation for prototype)
    conn.execute('UPDATE users SET balance = balance - ? WHERE username=?', (amount, from_user))
    conn.execute('UPDATE users SET balance = balance + ? WHERE username=?', (amount, to_user))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    init_db()
    app.run(debug=True)