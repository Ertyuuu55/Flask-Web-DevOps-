from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def dashboard():

    data_user = [
        {"id": 1, "nama": "Budi", "status": "Aktif", "poin": 85},
        {"id": 2, "nama": "Santi", "status": "Pending", "poin": 40},
        {"id": 3, "nama": "Iwan", "status": "Aktif", "poin": 95},
    ]

    total_user = len(data_user)
    avg_poin = sum(user['poin'] for user in data_user) / total_user
    return render_template("dashboard.html", users=data_user, total=total_user, rata_rata=avg_poin)

if __name__ == "__main__":
    app.run(debug=True)
