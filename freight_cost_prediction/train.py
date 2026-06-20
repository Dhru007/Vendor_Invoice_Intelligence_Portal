import joblib 
from pathlib import Path

from data_preprocessing import load_vendor_invoice_data, prepare_features,split_data
from model_evaluation import (
    train_linear_regression,
    train_decission_tree,
    train_random_forest,
    evaluate_model
    )

def main():
    db_path="../data/inventory.db"
    model_dir = Path("models")
    model_dir.mkdir(exist_ok=True)
    
    df = load_vendor_invoice_data(db_path)
    
    X,Y = prepare_features(df)
    X_train,X_test,Y_train,Y_test = split_data(X,Y)
    
    lr_model = train_linear_regression(X_train,Y_train)
    dt_model = train_decission_tree(X_train,Y_train)
    rf_model = train_random_forest(X_train,Y_train)
    
    results=[]
    results.append(evaluate_model(lr_model,X_test,Y_test,'linear_regression'))
    results.append(evaluate_model(dt_model,X_test,Y_test,'decission_tree'))
    results.append(evaluate_model(rf_model,X_test,Y_test,'random_forest'))
    
    best_model_info =min(results,key=lambda x:x["mae"])
    best_model_name = best_model_info["model_name"]
    
    best_model = {
        "linear_regression": lr_model,
        "decission_tree": dt_model,
        "random_forest": rf_model
    }[best_model_name]
    
    model_path= model_dir/"predict_fright_model.pkl"
    joblib.dump(best_model,model_path)
    
    print(f"\nbest model saaved: {best_model_name}")
    print(f"model_path: {model_path}")
    
    
if __name__=="__main__":
    main()
    