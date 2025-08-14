import os
from dotenv import load_dotenv
import pandas as pd
from sqlalchemy 
import create_engine

# Load environment variables from .env file
load_dotenv()

# Get variables from .env
user = os.getenv("USER")
password = os.getenv("PASSWORD")
host = os.getenv("HOST")
port = os.getenv("PORT")
database = os.getenv("DATABASE")

# SQLAlchemy connection
engine = create_engine(f"mysql+pymysql://{user}:{password}@{host}:{port}/{database}")

# CSV folder path
csv_folder = "/Users/aysegul/Documents/GitHub/Customer Behavior Analysis using SQL/dataset"

# Load all CSVs in folder
for file in os.listdir(csv_folder):
    if file.endswith(".csv"):
        file_path = os.path.join(csv_folder, file)
        table_name = file.replace(".csv", "")

        print(f"Uploading: {table_name}")
        df = pd.read_csv(file_path)
        df.to_sql(name=table_name, con=engine, if_exists="replace", index=False)

print("✅ All CSV files uploaded successfully!")