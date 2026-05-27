from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

model = pickle.load(open("salary_model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    experience = float(request.form["experience"])

    prediction = model.predict([[experience]])

    output = round(prediction[0], 2)

    return render_template(
        "index.html",
        prediction_text=f"Predicted Salary: ₹ {output}"
    )

if __name__ == "__main__":
    app.run(debug=True)