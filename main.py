
from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel
import joblib
model = joblib.load('model.pkl')
scaler = joblib.load('scaler.pkl')
print("Scaler ожидает признаков:", scaler.n_features_in_)



titanic_app = FastAPI()

class PersonSchema(BaseModel):
    p_class: int
    gender: str
    age: int
    sib_sp: int
    parch: int
    fare: float
    embarked: str


@titanic_app.post('/predict')
async def predict_person(person: PersonSchema):
    person_dict = person.dict()
    gender = person_dict.pop('gender')
    gender1_0 = [
        1 if gender == 'female' else 0
    ]

    embarked = person_dict.pop('embarked')
    embarked1_0 = [{'C': 0, 'Q': 1, 'S': 2}.get(embarked, 0)]

    person_data = list(person_dict.values()) + gender1_0 + embarked1_0
    scaled_data = scaler.transform([person_data])
    pred = model.predict(scaled_data)[0]
    return {'result': 'alive' if int(pred) == 1 else 'not alive'}


if __name__ == '__main__':
    uvicorn.run(titanic_app, host='127.0.0.1', port=8000)
