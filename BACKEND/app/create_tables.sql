CREATE TABLE Etudiants (
    id_etudiant SERIAL PRIMARY KEY,
    code INT,
    numero VARCHAR(7),
    prenom VARCHAR(100),
    nom VARCHAR(50),
    date_naissance DATE,
    classe VARCHAR,
    moyenne_générale FLOAT
);

CREATE TABLE Matieres (
    id_matiere SERIAL PRIMARY KEY,
    nom_matiere VARCHAR(50)
);

CREATE TABLE Notes (
    id_note SERIAL PRIMARY KEY,
    notes_de_devoir FLOAT,
    note_d’examen FLOAT,
    moyenne_par_matiere FLOAT,
    id_etudiant INT,
    id_matiere INT,

    FOREIGN KEY (id_etudiant) REFERENCES Etudiants(id_etudiant),
    FOREIGN KEY (id_matiere) REFERENCES Matieres(id_matiere)
);

