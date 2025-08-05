import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, LabelEncoder
 
 
def prep_data(data,columns_to_drop):
    total_rows, _ = data.shape
    X = pd.DataFrame(data)

    if columns_to_drop:
        for col in columns_to_drop:
            if col in X.columns:
                print(f"Dropping column as specified: {col}")
                X.drop(columns=[col], inplace=True)
    for col in X.columns:
        if X[col].isnull().sum() > 0.3 * total_rows:
            print(f"Dropping column with high missing values: {col}")
            X.drop(columns=[col], inplace=True)
    num_col = X.select_dtypes(include=['int', 'float']).columns.tolist()
    obj_col = X.select_dtypes(include=['object']).columns.tolist()

    # Encode categorical
    for col in obj_col:
        if X[col].isnull().any():
            X[col] = X[col].fillna(X[col].mode()[0])
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col])

    # Scale numerical
    for col in num_col:
        if X[col].isnull().any():
            X[col] = X[col].fillna(X[col].mean())
        scaler = StandardScaler()
        X[col] = scaler.fit_transform(X[[col]])
    try:
        X.to_csv("Export/clean_data.csv")
        print("Dataset Cleaned and Export Succesfully")
    except Exception as e:
        print(f"Couldn't Process Dataset {e} ")

Data_path = input("Enter the Path of Your File: ")


try:
    df = pd.read_csv(Data_path)
    print("Import Successfully .")
    columns = df.columns
    print("Here are the columns that are found in the Dataset\n")
    for col in range(1,len(columns)+1):
        print(col,"->",columns[col-1])
    col_to_remove = list(map(int,input("Write The column Numbers Seperated by Comma: ").split(",")))
    target=[]
    for col in range(1,len(columns)+1):
        if col in col_to_remove:
            target.append(columns[col-1])
    prep_data(df,target)
except Exception as e:
    print(f"Couldn't import The File {e} ")