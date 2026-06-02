import json
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime

CONNECTION = {
        "dbname": "db_projet",
        "user": "postgres",
        "password": "NKM",
        "host": "localhost",
        "port": "5432"
    }
def db_connection():
    return psycopg2.connect(**CONNECTION, cursor_factory=RealDictCursor)

connection = psycopg2.connect(
    host="localhost",
    database="db_projet",
    user="postgres",
    password='NKM'
)
print("Connexion réussie")

cursor = connection.cursor()

with open("/home/ndeye-khady-mbaye/Documents/Projet_Framework_Python_et_API/BACKEND/data/donnees_propres.json", "r", encoding="utf-8") as file:
    etudiants = json.load(file)

for etudiant in etudiants:

    date_naissance = datetime.strptime(
        etudiant["date_naissance"],
        "%d/%m/%Y"
    ).date()


connection.commit()

cursor.close()
connection.close()

print("Import terminé")

