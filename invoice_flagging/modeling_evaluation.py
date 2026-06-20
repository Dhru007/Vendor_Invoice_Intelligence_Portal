from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.metrics import accuracy_score, classification_report, make_scorer, f1_score
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)
def train_random_forest(X_train,Y_train):
    rf = RandomForestClassifier(
        random_state=42,
        n_jobs=-1
    )
    
    param_grid={
    "n_estimators": [100,200,300],
    "max_depth":[None,4,5,6],
    "min_samples_split":[2,3,5],
    "min_samples_leaf":[1,2,5],
    "criterion":['gini','entropy']
    }
    
    scorer = make_scorer(f1_score)
    grid_search =GridSearchCV(
    estimator=rf,
    param_grid=param_grid,
    scoring=scorer,
    cv=5,
    verbose=2,
    n_jobs=-1
    
    )
    grid_search.fit(X_train,Y_train)
    return grid_search

def evaluate_model(model, X_test, y_test, model_name):
    
    preds = model.predict(X_test)

    accuracy = accuracy_score(y_test, preds)
    precision = precision_score(y_test, preds, zero_division=0)
    recall = recall_score(y_test, preds, zero_division=0)
    f1 = f1_score(y_test, preds, zero_division=0)

    print(f"\n{model_name} Performance:")
    print(f"Accuracy : {accuracy:.2%}")
    print(f"Precision: {precision:.2%}")
    print(f"Recall   : {recall:.2%}")
    print(f"F1 Score : {f1:.2%}")

    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, preds))

    print("\nClassification Report:")
    print(classification_report(y_test, preds, zero_division=0))
    