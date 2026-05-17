import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

class Car(BaseModel):
    Brand: str
    Capacity: float
    Valves: float
    Accidents_or_damage: bool
    one_owner_vehicle:bool
    Personal_use_only:bool
    MPG_mean:float
    Mileage:float
    Usage_Intensity:float
    Ownership_History: int
    Engine_Power:float
    Fuel_Efficiency: float
    Gallons_Per_Year:float
    car_year: int

encoder=joblib.load("encoder.pkl")
model=joblib.load("modelG.pkl")
app=FastAPI()
@app.post('/predict')
async def predict(car: Car):

    idata=car.model_dump()
    idata2 = {}

    for key, val in idata.items():
        if key != 'car_year' and key != 'MPG_mean':
            if  key == 'one_owner_vehicle':
                idata2['1-owner vehicle'] = val
            else:
                idata2[key.replace('_', " ")] = val
        else:
            idata2[key] = val

    df = pd.DataFrame([idata2])
    encoded_data=encoder.transform(df[['Brand']])
    encoded_df = pd.DataFrame(encoded_data, columns=encoder.get_feature_names_out(['Brand']))
    df_f = pd.concat([df.drop(['Brand'], axis=1), encoded_df], axis=1)
    prediction=model.predict(df_f)[0].item()
    return prediction