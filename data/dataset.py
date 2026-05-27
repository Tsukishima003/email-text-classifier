import os
os.environ["KAGGLEHUB_CACHE"] = "./data/raw"
import kagglehub
path = kagglehub.dataset_download("scodepy/customer-support-intent-dataset")
print("Dataset downloaded to:", path)


