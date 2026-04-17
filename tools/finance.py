import yfinance as yf
import random

def obtenir_cours_action(symbole: str) -> str:
    """Cours yfinance."""
    symbole = symbole.strip().upper()
    try:
        t = yf.Ticker(symbole)
        h = t.history(period="2d")
        if len(h) < 2: return f"{symbole} indisponible."
        cur, prev, vol = h['Close'].iloc[-1], h['Close'].iloc[-2], h['Volume'].iloc[-1]
        var = ((cur - prev) / prev) * 100
        emo = '[HAUSSE]' if var >= 0 else '[BAISSE]'
        return f"{symbole} {emo} : {cur:.2f} $ ({var:+.2f}%) | Volume: {vol}"
    except Exception as e: return f"Erreur {symbole}: {str(e)}"

def obtenir_cours_crypto(symbole: str) -> str:
    """Cours simule."""
    cryptos = {"BTC": 67500.0, "ETH": 3200.0, "SOL": 175.0}
    s = symbole.strip().upper()
    if s not in cryptos: return f"Crypto '{s}' non trouvee."
    var = random.uniform(-5.0, 5.0)
    p = cryptos[s] * (1 + var / 100)
    emo = '[HAUSSE]' if var >= 0 else '[BAISSE]'
    return f"{s} {emo} : {p:.2f} $ ({var:+.2f}%)"
