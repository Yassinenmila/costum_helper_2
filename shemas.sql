
-- ==========================================
-- SMART DELIVERY MANAGEMENT SYSTEM (SDMS)
-- Database: PostgreSQL
-- ==========================================

-- 1. USERS
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(150) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role VARCHAR(30) NOT NULL
);

-- 2. ZONES
CREATE TABLE zones (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    code_postal VARCHAR(20)
);

-- 3. LIVREURS
CREATE TABLE livreurs (
    id SERIAL PRIMARY KEY,
    user_id INTEGER UNIQUE NOT NULL,
    vehicule VARCHAR(100),
    zone_id INTEGER,

    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (zone_id) REFERENCES zones(id)
);

-- 4. CLIENTS
CREATE TABLE clients (
    id SERIAL PRIMARY KEY,
    user_id INTEGER UNIQUE NOT NULL,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    telephone VARCHAR(20),
    adresse TEXT,

    FOREIGN KEY (user_id) REFERENCES users(id)
);

-- 5. DESTINATAIRES
CREATE TABLE destinataires (
    id SERIAL PRIMARY KEY,
    nom VARCHAR(100) NOT NULL,
    prenom VARCHAR(100) NOT NULL,
    telephone VARCHAR(20),
    adresse TEXT,
    email VARCHAR(150)
);

-- 6. COLIS
CREATE TABLE colis (
    id SERIAL PRIMARY KEY,
    description TEXT,
    poids FLOAT,
    statut VARCHAR(30) NOT NULL DEFAULT 'CREE',
    priorite VARCHAR(20) NOT NULL DEFAULT 'NORMALE',
    ville_destination VARCHAR(100),
    date_creation TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    client_id INTEGER NOT NULL,
    destinataire_id INTEGER NOT NULL,
    livreur_id INTEGER,
    zone_id INTEGER NOT NULL,

    FOREIGN KEY (client_id) REFERENCES clients(id),
    FOREIGN KEY (destinataire_id) REFERENCES destinataires(id),
    FOREIGN KEY (livreur_id) REFERENCES livreurs(id),
    FOREIGN KEY (zone_id) REFERENCES zones(id)
);

-- 7. HISTORIQUES_LIVRAISON
CREATE TABLE historiques_livraison (
    id SERIAL PRIMARY KEY,
    colis_id INTEGER NOT NULL,
    statut VARCHAR(30) NOT NULL,
    date_changement TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    commentaire TEXT,

    FOREIGN KEY (colis_id) REFERENCES colis(id)
);
