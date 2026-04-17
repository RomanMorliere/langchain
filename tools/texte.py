def resumer_texte(texte: str) -> str:
    # Resume bref
    words = texte.split()
    return f"Resume: {' '.join(words[:20])}... ({len(words)} mots)"

def formater_rapport(input_str: str) -> str:
    # Rapport cle:val
    res = "RAPPORT:\n"
    for p in input_str.split('|'):
        if ':' in p:
            k, v = p.split(':', 1)
            res += f"- {k.strip()}: {v.strip()}\n"
    return res

def extraire_mots_cles(texte: str) -> str:
    # Top mots
    vides = {'le','la','les','un','une','des','de','du','en','et','ou','est','sont'}
    m = [w for w in texte.lower().split() if w not in vides and len(w) > 3]
    return f"Mots-cles: {', '.join(set(m[:10]))}"
