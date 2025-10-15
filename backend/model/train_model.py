import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer 
import joblib

def train_model(df):
    '''Train a RandomForestRegressor model on the given dataframe'''

    # Separate target and features
    X = df.drop('mpg', axis=1)
    y = df['mpg']

    # Identify categorical and numerical columns
    categorical_cols = X.select_dtypes(include=['object', 'category']).columns
    numerical_cols = X.select_dtypes(exclude=['object', 'category']).columns

    print("Categorical columns:", categorical_cols)
    print("Numerical columns:", numerical_cols)

    # Define preprocessing for numerical and categorical data
    numerical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='mean'))  # Fill NaNs with mean
    ])

    categorical_transformer = Pipeline(steps=[
        ('imputer', SimpleImputer(strategy='most_frequent')),  # Fill NaNs with mode
        ('encoder', OneHotEncoder(handle_unknown='ignore'))
    ])

    # Combine preprocessing for both column types
    preprocessor = ColumnTransformer(
        transformers=[
            ('num', numerical_transformer, numerical_cols),
            ('cat', categorical_transformer, categorical_cols)
        ]
    )

    # Create pipeline with preprocessing and model
    model = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('regressor', RandomForestRegressor(random_state=42))
    ])

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    # Fit the model
    model.fit(X_train, y_train)

    # Save model
    joblib.dump(model, 'random_forest_model.pkl')
    print("Model trained and saved successfully!")

    return model
