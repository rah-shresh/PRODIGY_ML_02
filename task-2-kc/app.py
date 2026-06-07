from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

# Load saved KMeans model
model = joblib.load("kmeans_model.pkl")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    income = float(request.form["income"])
    spending = float(request.form["spending"])

    cluster = model.predict([[income, spending]])[0]

    customer_types = {
        0: "Average Customer",
        1: "VIP Customer",
        2: "Low Income High Spending",
        3: "High Income Low Spending",
        4: "Budget Customer"
    }

    result = customer_types.get(cluster, "Unknown")

    return render_template(
        "index.html",
        prediction=f"Cluster {cluster} - {result}",
        income=income,
        spending=spending
    )

if __name__ == "__main__":
    app.run(debug=True)