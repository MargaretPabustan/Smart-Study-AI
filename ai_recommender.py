from pathlib import Path # A library used to work with file paths in a more convenient way

import pandas as pd # pandas - A library used for data analysis

from sklearn.model_selection import train_test_split #A library used to split the dataset into training and testing data
from sklearn.tree import DecisionTreeClassifier #Machine Learning Algorithm - Decision Tree Classifyer

#Import necessary modules from sklearn library which will evaluate accuracy, and generate confusion matrix and classification report for the model's performance
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


# Features used by the machine learning model - Input variables used by the model to make predictions
FEATURES = [
    "days_until_deadline",
    "difficulty",
    "subject_priority",
    "estimated_hours"
]

# Possible prediction labels - 3 possible categories the model can predict
LABELS = ["High", "Medium", "Low"]

# Method that trains the model and evaluates its performance
def train_model():
    """Loads the dataset, trains the model and evaluates its performance."""

    # Locate the CSV file -> Where the data is stored
    data_path = Path(__file__).parent / "data" / "study_data.csv"

    # Load the dataset using the pandas library
    data = pd.read_csv(data_path)

    # Separate features and labels
    X = data[FEATURES]
    y = data["priority_label"]

    # Split the dataset into training and testing data, stratify=y ensures that the proportion of each class is maintained in both the training and testing sets
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # Create a Decision Tree Classifier model
    model = DecisionTreeClassifier(max_depth=4, random_state=42)

    #Training the model with the training dataset
    model.fit(X_train, y_train)

     # Make predictions using the testing dataset
    predictions = model.predict(X_test)

    # Calculate model accuracy
    accuracy = accuracy_score(y_test, predictions)

    # Generate confusion matrix and classification report
    cm = confusion_matrix(y_test, predictions, labels=LABELS)
    report = classification_report(
        y_test,
        predictions,
        labels=LABELS,
        output_dict=True,
        zero_division=0
    )
        # Return the trained model and its evaluation results 
    return model, accuracy, cm, report


# Function that predicts the priority of a newly added study task
def predict_priority(model, days_until_deadline, difficulty, subject_priority, estimated_hours):

    # Store the new task's input features in a pandas DataFrame
    task_data = pd.DataFrame([{
        "days_until_deadline": days_until_deadline,
        "difficulty": difficulty,
        "subject_priority": subject_priority,
        "estimated_hours": estimated_hours
    }])

    # Use the trained Decision Tree model to predict the task's priority
    prediction = model.predict(task_data)[0]

    # Return the predicted priority label (High, Medium or Low)
    return prediction


# Function that identifies the importance of each feature in the Decision Tree model
#Purpose: To understand which features have the most influence on the model's predictions, helping to interpret the model's decision-making process.
def get_feature_importance(model):

    # Store feature names and their importance scores in a DataFrame
    importance = pd.DataFrame({
        "Feature": FEATURES,
        "Importance": model.feature_importances_
    })

    # Sort features from highest to lowest importance
    importance = importance.sort_values(
        by="Importance",
        ascending=False
    )

    # Return the feature importance results
    return importance




