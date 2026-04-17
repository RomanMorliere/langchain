import requests

def convertir_devise(montant: float, devise_source: str, devise_cible: str) -> str:
    # API Change
    try:
        r = requests.get(f"https://api.frankfurter.app/latest?amount={montant}&from={devise_source.upper()}&to={devise_cible.upper()}", timeout=5)
        d = r.json()
        res = d['rates'][devise_cible.upper()]
        return f"{montant} {devise_source} = {res:.2f} {devise_cible}"
    except: return "Erreur API"
