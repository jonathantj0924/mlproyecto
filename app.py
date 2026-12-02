#Construccion del mesero 
#es con fast app

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse #para correrlo en la nube
from pydantic import BaseModel, Field #Slvaguardas de segurida obliga a que sea los datos 


from src.pipeline.predict_pipeline import CustomData, PredictPipeline

# Inicializamos la aplicación FastAPI
app = FastAPI(
    title="API de Predicción de Notas de Estudiantes",
    description="Microservicio desarrollado con FastAPI para predecir la nota de matemáticas usando MLOps.",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # Permite cualquier origen (tu HTML local)
    allow_credentials=True,
    allow_methods=["*"],        # Permite POST, GET, OPTIONS, etc.
    allow_headers=["*"],
)



# 1. Definimos el esquema de validación con Pydantic
# Si el usuario envía un dato incorrecto, FastAPI lo rechaza automáticamente con un mensaje claro
class StudentItem(BaseModel):
    gender: str = Field(..., example="female")
    race_ethnicity: str = Field(..., example="group B")
    parental_level_of_education: str = Field(..., example="bachelor's degree")
    lunch: str = Field(..., example="standard")
    test_preparation_course: str = Field(..., example="none")
    reading_score: float = Field(..., ge=0, le=100, example=72.0)
    writing_score: float = Field(..., ge=0, le=100, example=74.0)


@app.get("/")
def home():
    """Ruta principal: Entrega la interfaz gráfica directamente al navegador."""
    return FileResponse("AplicacionUsuario.html") # para cambair la interfaz de fst appi para qeu corra la app la demo 


@app.get("/")
def home():
    """Ruta básica para comprobar que el servicio está encendido."""
    return {
        "status": "online",
        "message": "Bienvenido a la API de Machine Learning. Visita /docs para probar el modelo interactivamente."
    }


@app.post("/predict")
def predict_datapoint(student: StudentItem):
    """
    Ruta que recibe los datos de un alumno, los procesa a través del
    pipeline de predicción y retorna la nota estimada de matemáticas.
    """
    try:
        # 1. Pasamos los datos validados por Pydantic a nuestra clase CustomData
        data = CustomData(
            gender=student.gender,
            race_ethnicity=student.race_ethnicity,
            parental_level_of_education=student.parental_level_of_education,
            lunch=student.lunch,
            test_preparation_course=student.test_preparation_course,
            reading_score=student.reading_score,
            writing_score=student.writing_score
        )

        # 2. Convertimos a DataFrame con los nombres exactos de columnas
        pred_df = data.get_data_as_data_frame()

        # 3. Llamamos al pipeline de predicción
        predict_pipeline = PredictPipeline()
        results = predict_pipeline.predict(pred_df)

        # 4. Devolvemos el resultado en formato JSON
        return {
            "success": True,
            "prediccion": round(float(results[0]), 2)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    # Arrancamos el servidor local en el puerto 8000
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)