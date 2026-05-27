import pandas as pd
import mailbox

BASE = "data/data/raw/datasets/scodepy/customer-support-intent-dataset/versions/1/"

train = pd.read_csv(BASE + "Bitext_Sample_Customer_Service_Training_Dataset.csv")
val   = pd.read_csv(BASE + "Bitext_Sample_Customer_Service_Validation_Dataset.csv")
test  = pd.read_csv(BASE + "Bitext_Sample_Customer_Service_Testing_Dataset.csv")

print(f"train:{train.shape} | val{val.shape} | test:{test.shape}  ")
print(train.columns.tolist())
print(train.iloc[0].to_dict())
print(train.dtypes)

for col in train.columns:
    if train[col].nunique() < 100:
        print(f"{col} ({train[col].nunique()} unique)")
        print(train[col].value_counts().head(20))