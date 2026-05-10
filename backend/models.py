from pydantic import BaseModel

class Health(BaseModel):
    name: str
    age: int
    weight: float
    height: float
    bp: str
    sugar: float
    heart_rate: int
    sleep: float
    steps: int

class Medication(BaseModel):
    medicine: str
    dosage: str
    time: str
    status: str

class Goal(BaseModel):
    goal: str
    target: int
    progress: int