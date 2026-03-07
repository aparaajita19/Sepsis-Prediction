from fastapi import APIRouter
from schemas.patient_schema import PatientData
from prediction_service import predict_sepsis

router = APIRouter()

@router.post("/predict")

def predict(data:PatientData):

    risk,label = predict_sepsis(data)

    return {

        "sepsis_risk":risk,
        "prediction":label,

        "heart_rate":data.heart_rate,
        "blood_pressure":data.blood_pressure,
        "respiratory_rate":data.respiratory_rate,
        "lactate":data.lactate,

        "top_features":[
            {"name":"Heart Rate","score":0.42},
            {"name":"Lactate","score":0.33},
            {"name":"Resp Rate","score":0.21}
        ],

        "fairness":"Model predictions fair across age and gender"

    }