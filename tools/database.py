import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'database.db')

def rechercher_client(query: str) -> str:
    # SQL recherche client
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT nom, solde_compte, type_compte FROM clients WHERE id = ? OR nom LIKE ?", (query.upper(), f"%{query}%"))
    c = cursor.fetchone()
    conn.close()
    return f"Client: {c[0]} | Solde: {c[1]:.2f} EUR | Type: {c[2]}" if c else "Aucun client."

def rechercher_produit(query: str) -> str:
    # SQL recherche produit
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT nom, prix_ht, stock FROM produits WHERE id = ? OR nom LIKE ?", (query.upper(), f"%{query}%"))
    p = cursor.fetchone()
    conn.close()
    if not p: return "Aucun produit."
    ht = p[1]
    return f"Produit: {p[0]} | HT: {ht:.2f} EUR | TTC (20%): {ht*1.2:.2f} EUR | Stock: {p[2]}"
