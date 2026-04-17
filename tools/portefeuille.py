import yfinance as yf

def calculer_portefeuille(input_str: str) -> str:
    # Valeur portefeuille
    res, total = [], 0
    for l in input_str.split('|'):
        try:
            s, q = l.split(':')
            p = yf.Ticker(s.upper()).history(period="1d")['Close'].iloc[-1]
            v = p * float(q)
            total += v
            res.append(f"{s}: {v:.2f}")
        except: res.append(f"{l}: Error")
    return "\n".join(res) + f"\nTotal: {total:.2f} USD"
