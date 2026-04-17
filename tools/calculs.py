def calculer_tva(prix_ht: float, taux_tva: float) -> str:
    """Calcul TVA et prix TTC."""
    montant_tva = prix_ht * (taux_tva / 100)
    prix_ttc = prix_ht + montant_tva
    return f"HT: {prix_ht:.2f} € | TVA({taux_tva}%): {montant_tva:.2f} € | TTC: {prix_ttc:.2f} €"
 
def calculer_interets_composes(capital: float, taux_annuel: float, duree_annees: int) -> str:
    """Interets composes."""
    capital_final = capital * ((1 + taux_annuel/100) ** duree_annees)
    return f"Capital final : {capital_final:,.2f} € (gain : {capital_final-capital:,.2f} €)"
 
def calculer_marge(prix_vente: float, cout_achat: float) -> str:
    """Marge commerciale."""
    if cout_achat <= 0: return "Erreur : Cout achat doit etre > 0."
    marge = prix_vente - cout_achat
    taux_marge = (marge / cout_achat) * 100
    return f"Marge : {marge:.2f} € | Taux de marge : {taux_marge:.1f}%"
 
def calculer_mensualite_pret(capital: float, taux_annuel: float, duree_mois: int) -> str:
    """Mensualite pret."""
    if duree_mois <= 0: return "Erreur : Duree doit etre > 0."
    K, r, n = capital, taux_annuel/100/12, duree_mois
    if r == 0: return f"Mensualité : {K/n:.2f} €/mois"
    M = K * (r * (1+r)**n) / ((1+r)**n - 1)
    return f"Mensualité : {M:.2f} €/mois | Coût total : {M*n:,.2f} €"
