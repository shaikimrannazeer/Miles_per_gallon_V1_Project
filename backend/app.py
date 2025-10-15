from flask import Flask, jsonify, request
# flask is to create the api
# jsonify is to convert the data to json format
# request is to get the data from the request through streamlit

import joblib
import pandas as pd 

app = Flask(__name__)   # create the flask app
model = joblib.load('random_forest_model.pkl')  # load the trained model    


@app.route('/predict', methods=['POST'])
def predict():
    """API endpoint to get predictions from the model."""
    try:
        data = request.json 
        input_df = pd.DataFrame([{
    "cylinders": data["cylinders"],
    "displacement": data["displacement"],
    "horsepower": data["horsepower"],
    "weight": data["weight"],
    "acceleration": data["acceleration"],
    "model_year": data["model_year"],
    "origin": data["origin"],
    "name": "car"  # placeholder to match training columns
}])

        prediction = model.predict(input_df)
        return jsonify({"prediction": prediction[0]})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)
