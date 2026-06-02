import json 
import psycopg2
from fastapi import FastAPI, Query
from app.database import db_connection
from pydantic import BaseModel
from datetime import date

class Etudiant(BaseModel):
    code: int
    numero: str
    prenom: str
    nom: str
    date_naissance: date
    classe: str
    moyenne_generale: float

app = FastAPI()

@app.get("/api/v1/health")
def health():
    return {
        "status": "OK",
        "message": "API opérationnelle"
    }

@app.get("/api/v1/etudiants")
def get_etudiant(page: int = Query(1, ge=1,), size: int = Query(5, ge=1)):
    limit = size
    offset = (page - 1) * size 
    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute("SElECT COUNT(*) FROM etudiants;")
    total_db = cursor.fetchone()
    
    cursor.execute("SELECT * FROM etudiants LIMIT %s OFFSET %s;", (limit,offset))
    etudiant = cursor.fetchall()
    cursor.close()
    conn.close()
    return {"total":total_db,
            "etudiant": etudiant}

@app.get("/api/v1/etudiants/{id}")
def return_etudiant(id: int):
    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id_etudiant, code, numero, nom, prenom, date_naissance, classe, moyenne_générale" \
    " FROM etudiants WHERE id_etudiant = %s",(id,))
    row = cursor.fetchone()

    cursor.close()
    conn.close()

    if row is None:
        return {"message": "Étudiant introuvable"}

    return row
    

@app.post("/api/v1/etudiants")
def create_etudiant(etudiant: Etudiant):
    conn = db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO etudiants (
            code, numero, prenom, nom,
            date_naissance, classe, moyenne_générale
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING id_etudiant;
        """,
        (
            etudiant.code,
            etudiant.numero,
            etudiant.prenom,
            etudiant.nom,
            etudiant.date_naissance,
            etudiant.classe,
            etudiant.moyenne_generale
        )
    )

    new_id = cursor.fetchone()
    conn.commit()

    cursor.close()
    conn.close()

    return {"message": "Étudiant créé", "id": new_id}

@app.put("/PUT/PATCH/api/v1/etudiants/{id}")
def update_etudiant(id: int, etudiant: Etudiant):
    conn = db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE etudiants
        SET code = %s,
            numero = %s,
            prenom = %s,
            nom = %s,
            date_naissance = %s,
            classe = %s,
            moyenne_générale = %s
        WHERE id_etudiant = %s;
        """,
        (
            etudiant.code,
            etudiant.numero,
            etudiant.prenom,
            etudiant.nom,
            etudiant.date_naissance,
            etudiant.classe,
            etudiant.moyenne_generale,
            id
        )
    )

    conn.commit()
    cursor.close()
    conn.close()

    return {"message": "Étudiant mis à jour"}

@app.delete("/etudiants/{id}")
def delete_etudiant(id: int):
    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "DELETE FROM etudiants WHERE id_etudiant = %s;",
        (id,)
    )
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": "Étudiant supprimé"}

@app.get("/api/v1/matieres")
def recuperer_matiere(id: int):
    conn = db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT nom_matiere FROM Matieres")