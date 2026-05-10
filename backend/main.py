from fastapi import FastAPI
from backend.database import get_db, create_tables
from backend.models import Health, Medication, Goal

app = FastAPI()

create_tables()

@app.get("/")
def home():
    return {"message": "Healthcare backend running"}

@app.post("/health")
def add_health(data: Health):
    height_m = data.height / 100
    bmi = round(data.weight / (height_m * height_m), 2)

    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO health
    (name, age, weight, height, bmi, bp, sugar, heart_rate, sleep, steps)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        data.name,
        data.age,
        data.weight,
        data.height,
        bmi,
        data.bp,
        data.sugar,
        data.heart_rate,
        data.sleep,
        data.steps
    ))

    conn.commit()
    conn.close()

    return {"message": "Health data saved", "bmi": bmi}

@app.get("/health")
def get_health():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM health")
    rows = cur.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.post("/medication")
def add_medication(data: Medication):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO medications (medicine, dosage, time, status)
    VALUES (?, ?, ?, ?)
    """, (
        data.medicine,
        data.dosage,
        data.time,
        data.status
    ))

    conn.commit()
    conn.close()

    return {"message": "Medication saved"}

@app.get("/medication")
def get_medication():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM medications")
    rows = cur.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.post("/goals")
def add_goal(data: Goal):
    conn = get_db()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO goals (goal, target, progress)
    VALUES (?, ?, ?)
    """, (
        data.goal,
        data.target,
        data.progress
    ))

    conn.commit()
    conn.close()

    return {"message": "Goal saved"}

@app.get("/goals")
def get_goals():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM goals")
    rows = cur.fetchall()
    conn.close()
    return [dict(row) for row in rows]

@app.get("/medical-info/{topic}")
def medical_info(topic: str):
    info = {
        "diabetes": {
            "summary": "Diabetes is a condition where blood sugar level becomes high. Regular monitoring, healthy diet, exercise and doctor consultation are important.",
            "source": "WHO, ICMR, MoHFW"
        },
        "bp": {
            "summary": "Blood pressure monitoring helps detect high BP or low BP. Normal BP is around 120/80 mmHg.",
            "source": "WHO, MoHFW"
        },
        "bmi": {
            "summary": "BMI is Body Mass Index. It is calculated using height and weight.",
            "source": "WHO"
        },
        "fever": {
            "summary": "Fever is increased body temperature. Drink water, take rest and consult doctor if fever continues.",
            "source": "WHO, MoHFW"
        }
    }

    return info.get(topic.lower(), {
        "summary": "Topic not found. Please consult a doctor.",
        "source": "Doctor consultation recommended"
    })