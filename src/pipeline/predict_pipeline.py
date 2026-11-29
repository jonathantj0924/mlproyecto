import os
import sys
import pandas as pd
from src.exception import CustomException
from src.utils import load_object


class CustomData:
    """
    Esta clase se encarga de mapear todos los datos recibidos
    y convertirlos en un DataFrame de Pandas con los nombres exactos
    que espera el preprocessor.pkl.
    """
    def __init__(
        self,
        gender: str,
        race_ethnicity: str,
        parental_level_of_education: str,
        lunch: str,
        test_preparation_course: str,
        reading_score: float,
        writing_score: float,
    ):
        self.gender = gender
        self.race_ethnicity = race_ethnicity
        self.parental_level_of_education = parental_level_of_education
        self.lunch = lunch
        self.test_preparation_course = test_preparation_course
        self.reading_score = reading_score
        self.writing_score = writing_score

    def get_data_as_data_frame(self) -> pd.DataFrame:
        try:
            custom_data_input_dict = {
                "gender": [self.gender],
                "race_ethnicity": [self.race_ethnicity],
                "parental_level_of_education": [self.parental_level_of_education],
                "lunch": [self.lunch],
                "test_preparation_course": [self.test_preparation_course],
                "reading_score": [self.reading_score],
                "writing_score": [self.writing_score],
            }

            return pd.DataFrame(custom_data_input_dict)

        except Exception as e:
            raise CustomException(e, sys)


            

class PredictPipeline:
    def __init__(self):
        pass

    def predict(self, features: pd.DataFrame): #las entrenas son dataframes de pandas 
        """
        Carga los archivos pickle (preprocesador y modelo)
        y realiza la predicción matemática sobre el DataFrame recibido.
        """
        try:
            # Rutas hacia los frascos congelados en artifacts
            model_path = os.path.join("artifacts", "model.pkl")
            preprocessor_path = os.path.join("artifacts", "preprocessor.pkl")

            # Descongelamos los objetos usando load_object de utils.py
            model = load_object(file_path=model_path)
            preprocessor = load_object(file_path=preprocessor_path)

            # 1. Limpiamos y escalamos las columnas exactamente como se entrenaron
            data_scaled = preprocessor.transform(features)

            # 2. El modelo genera las predicciones
            preds = model.predict(data_scaled)

            return preds

        except Exception as e:
            raise CustomException(e, sys)