from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates
import pickle
import numpy as np
import os

app = FastAPI()

# Absolute path ensure karta hai ki templates hamesha load hon
base_dir = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(base_dir, "templates"))

# Model Loading
try:
    with open('model/model.pkl', 'rb') as f:
        model_data = pickle.load(f)
    with open('model/preprocessor.pkl', 'rb') as f:
        scaler = pickle.load(f)
    
    # Handling dictionary format
    model = model_data[list(model_data.keys())[0]] if isinstance(model_data, dict) else model_data
    print("All systems go! Model and Scaler loaded.")
except Exception as e:
    print(f" Initialization Error: {e}")

@app.get("/")
async def home(request: Request):
    # Fixed Syntax: request ko alag se pass karna mandatory hai
    return templates.TemplateResponse(
        request=request, 
        name="index.html", 
        context={}
    )

@app.post("/predict")
async def predict(request: Request, 
                  temp: float = Form(...), 
                  humidity: float = Form(...), 
                  wind_speed: float = Form(...), 
                  wind_dir: float = Form(...), 
                  pressure: float = Form(...)):
    try:
        input_data = np.array([[temp, humidity, wind_speed, wind_dir, pressure]])
        scaled_data = scaler.transform(input_data)
        prediction = model.predict(scaled_data)[0]
        
        status = "OPTIMAL" if prediction >= 5.0 else "WARNING"
        
        return templates.TemplateResponse(
            request=request, 
            name="predict.html", 
            context={
                "prediction": round(float(prediction), 2), 
                "status": status
            }
        )
    except Exception as e:
        print(f"Prediction Error: {e}")
        return {"error": "Internal Prediction Error"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)