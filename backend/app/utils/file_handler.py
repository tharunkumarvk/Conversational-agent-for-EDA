import os
import pandas as pd
from app.config import UPLOAD_DIR
from uuid import uuid4

def save_uploaded_file(file) -> str:
    file_id = str(uuid4())
    filepath = os.path.join(UPLOAD_DIR, f"{file_id}_{file.filename}")
    with open(filepath, "wb") as buffer:
        buffer.write(file.file.read())
    return filepath

def read_excel(filepath: str) -> pd.DataFrame:
    return pd.read_excel(filepath)

def save_df_to_csv(df: pd.DataFrame) -> str:
    output_path = os.path.join(UPLOAD_DIR, f"processed_{uuid4().hex}.csv")
    df.to_csv(output_path, index=False)
    return output_path
    