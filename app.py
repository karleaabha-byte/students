from flask import Flask, render_template

app = Flask(__name__)

students = [
    {
        "name": "Aabha K",
        "sap_id": "500123456",
        "roll_no": "DS101",
        "marks": "89",
        "gender": "Female"
    },
    {
        "name": "Rahul Sharma",
        "sap_id": "500987654",
        "roll_no": "DS102",
        "marks": "92",
        "gender": "Male"
    }
]

@app.route("/")
def home():
    return render_template("index.html", students=students)

if __name__ == "__main__":
    app.run(debug=True)