from pydantic import BaseModel

class PatientData(BaseModel):

    age:int
    gender:str
    heart_rate:float
    blood_pressure:float
    lactate:float
    respiratory_rate:float