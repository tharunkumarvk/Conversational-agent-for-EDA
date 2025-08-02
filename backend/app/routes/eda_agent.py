from fastapi import APIRouter, UploadFile, File, Form
from fastapi.responses import FileResponse
from app.utils.file_handler import save_uploaded_file, read_excel, save_df_to_csv
from app.services.ollama_llm import ask_ollama
import pandas as pd

router = APIRouter()

@router.post("/analyze")
async def analyze_excel(file: UploadFile = File(...), instruction: str = Form(...)):
    filepath = save_uploaded_file(file)
    df = read_excel(filepath)
    
    # Send schema + sample to model
    schema = f"Columns: {df.columns.tolist()}\nSample:\n{df.head(2).to_string()}"
    prompt = f"{schema}\n\nInstruction: {instruction}\n\nAct as a data expert. Return only the final DataFrame as a CSV string."

    response = await ask_ollama(prompt)
    
    # Parse LLM response (very simple parsing for now)
    from io import StringIO
    new_df = pd.read_csv(StringIO(response))

    # Save processed CSV
    output_path = save_df_to_csv(new_df)
    
    return FileResponse(output_path, filename="processed.csv", media_type="text/csv")
