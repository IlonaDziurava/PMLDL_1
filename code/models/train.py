# code/models/train.py
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib
import os

def main():
    # load dataset
    df = pd.read_csv("data/CollegePlacement.csv")
    
    # encode target
    df["Placement"] = df["Placement"].map({"Yes": 1, "No": 0})
    
    # encode categorical features
    df["Internship_Experience"] = df["Internship_Experience"].map({"Yes": 1, "No": 0})
    
    # select features (drop ID and target)
    X = df.drop(columns=["College_ID", "Placement"])
    y = df["Placement"]
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # train logistic regression
    model = LogisticRegression(max_iter=5000)
    model.fit(X_train, y_train)
    
    # evaluate
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"Accuracy: {acc:.2f}")
    
    os.makedirs("models", exist_ok=True)
    joblib.dump({"model": model, "feature_names": X.columns.tolist()}, "models/model.pkl")
    print("Model saved to models/model.pkl")

if __name__ == "__main__":
    main()
