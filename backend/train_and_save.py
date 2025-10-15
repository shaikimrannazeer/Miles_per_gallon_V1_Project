"""
The purpose of this file is to load the data from load.py,
train the model using train_model.py, and save the trained model to a file.
"""
import joblib
from data.load_data import load_data
from model.train_model import train_model

def train_and_save():
    """Load the data, train the model, and save the trained model to a file"""

    # Load the data
    df = load_data()
    print("Data loaded successfully!")

    # Train the model (saving happens inside train_model.py)
    model = train_model(df)
    print("Model training completed successfully!")

    # Save the trained model to a file
    joblib.dump(model, 'random_forest_model.pkl')
    print("Model saved to 'random_forest_model.pkl'")

if __name__ == "__main__":
    train_and_save()