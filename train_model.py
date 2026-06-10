import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import accuracy_score
import pickle
import os

np.random.seed(42)
n = 800

streams = ["Science (Bio)", "Science (Maths)", "Commerce", "Arts"]
incomes = ["Below 1L", "1L-3L", "3L-6L", "Above 6L"]
interests_list = ["Technology", "Medicine", "Teaching", "Data & Analytics",
                  "Government Jobs", "Business", "Law", "Design"]

def assign_career(stream, marks, interest, income):
    if stream == "Science (Bio)":
        if marks >= 85 and interest in ["Medicine"]:
            return "Doctor / MBBS"
        elif interest in ["Teaching"]:
            return "Biology Teacher / Professor"
        elif marks >= 70:
            return "Pharmacist / Nurse"
        else:
            return "Lab Technician"
    elif stream == "Science (Maths)":
        if interest in ["Technology", "Data & Analytics"]:
            return "Data Scientist / ML Engineer"
        elif marks >= 85:
            return "Software Engineer"
        elif interest in ["Government Jobs"]:
            return "TNPSC / Government Job"
        else:
            return "Business Analyst"
    elif stream == "Commerce":
        if interest in ["Business"]:
            return "Entrepreneur / MBA"
        elif interest in ["Government Jobs"]:
            return "Bank PO / CA"
        elif marks >= 75:
            return "Chartered Accountant"
        else:
            return "Accountant / Finance"
    else:
        if interest in ["Law"]:
            return "Lawyer / LLB"
        elif interest in ["Teaching"]:
            return "Teacher / Professor"
        elif interest in ["Government Jobs"]:
            return "UPSC / IAS / IPS"
        else:
            return "Journalist / Media"

rows = []
for _ in range(n):
    stream   = np.random.choice(streams)
    marks    = np.random.randint(40, 101)
    interest = np.random.choice(interests_list)
    income   = np.random.choice(incomes)
    career   = assign_career(stream, marks, interest, income)
    rows.append({"stream": stream, "marks": marks,
                 "interest": interest, "income": income, "career": career})

df = pd.DataFrame(rows)

le_stream   = LabelEncoder()
le_interest = LabelEncoder()
le_income   = LabelEncoder()
le_career   = LabelEncoder()

df["stream_enc"]   = le_stream.fit_transform(df["stream"])
df["interest_enc"] = le_interest.fit_transform(df["interest"])
df["income_enc"]   = le_income.fit_transform(df["income"])
df["career_enc"]   = le_career.fit_transform(df["career"])

X = df[["stream_enc", "marks", "interest_enc", "income_enc"]]
y = df["career_enc"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)
print(f"✅ Model Accuracy: {acc*100:.1f}%")

os.makedirs("model", exist_ok=True)
pickle.dump(model,       open("model/career_model.pkl", "wb"))
pickle.dump(le_stream,   open("model/le_stream.pkl",    "wb"))
pickle.dump(le_interest, open("model/le_interest.pkl",  "wb"))
pickle.dump(le_income,   open("model/le_income.pkl",    "wb"))
pickle.dump(le_career,   open("model/le_career.pkl",    "wb"))

print("✅ Model saved to model/ folder!")