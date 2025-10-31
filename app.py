from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('users.db')
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, balance REAL)')
    conn.execute('INSERT OR IGNORE INTO users (username, balance) VALUES ("user1", 1000)')
    conn.commit()
    conn.close()

# Model: Data handling
class UserModel:
    @staticmethod
    def get_balance(username):
        conn = sqlite3.connect('users.db')
        balance = conn.execute('SELECT balance FROM users WHERE username=?', (username,)).fetchone()
        conn.close()
        return balance[0] if balance else 0

    @staticmethod
    def transfer(from_user, to_user, amount):
        conn = sqlite3.connect('users.db')
        conn.execute('UPDATE users SET balance = balance - ? WHERE username=?', (amount, from_user))
        conn.execute('UPDATE users SET balance = balance + ? WHERE username=?', (amount, to_user))
        conn.commit()
        conn.close()

# Controller: Routes
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/balance')
def balance():
    balance = UserModel.get_balance('user1')
    return render_template('balance.html', balance=balance)

@app.route('/transfer', methods=['POST'])
def transfer():
    to_user = request.form['to_user']
    amount = float(request.form['amount'])
    UserModel.transfer('user1', to_user, amount)
    return redirect('/balance')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)