# Agent LangChain - Projet de Fin de TP

Ce projet implémente un agent conversationnel utilisant LangChain, OpenAI, et divers outils pour interroger une base de données, chercher sur le web, et calculer des valeurs de portefeuille boursier.

## Prérequis

- Python 3.9+
- Clé API OpenAI
- Clé API Tavily (pour la recherche web)

## Installation

1. Installer les dépendances :
```bash
pip install -r requirements.txt
pip install fastapi uvicorn streamlit yfinance langchain-community langchain-experimental langchain-openai
```

2. Configurer l'environnement :
Copiez le fichier `.env.example` en `.env` et remplissez vos clés API :
```bash
cp .env.example .env
```

3. Initialiser la base de données SQLite :
```bash
python init_db.py
```

## Démarrage

Plusieurs interfaces sont disponibles :

### 1. Mode Console (Interactif)
```bash
python main.py
```

### 2. Interface Web (Streamlit)
```bash
streamlit run app.py
```

### 3. API REST (FastAPI)
```bash
uvicorn api:app --reload
```
L'API sera accessible sur `http://localhost:8000`. Vous pouvez tester avec :
```bash
curl -X POST http://localhost:8000/api/agent/query -H "Content-Type: application/json" -d '{"query": "Quelles sont les infos de Marie Dupont ?"}'
```
