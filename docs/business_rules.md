# Règles métier — African Timber Import Agent

## R1 — Conformité EUDR (Déforestation zéro)

- Chaque importateur doit déclarer l'origine géographique du bois (pays, région, parcelle).
- Le système vérifie que le bois ne provient pas d'une zone de déforestation illégale (post-2020).
- Une réponse sans vérification EUDR est bloquée (fail-closed).

**Exemple d'entrée :**
```
"Ce bois de teck du Cameroun est-il conforme EUDR ?"
```

**Résultat correct :**
```
✅ Conforme EUDR — origine : Cameroun, région Centre, parcelle n°4521
📅 Dernière vérification satellite : 2025-11-15
⚠️ Risque : faible
```

**Cas limite :** Bois sans origine connue → réponse : "Origine inconnue, non conforme EUDR par défaut."

**Test :** `scripts/check_eudr.py` — 10 cas de bois connus (5 conformes, 5 non conformes).

---

## R2 — Matching fournisseurs

- Un fournisseur est recommandé uniquement s'il a une certification FSC ou PEFC valide.
- Le score de correspondance inclut : prix, délai de livraison, certification, historique de défauts.
- Un fournisseur avec > 3 défauts récents est exclu automatiquement.

**Exemple d'entrée :**
```
"Trouve un fournisseur de bois d'acajou au Ghana, budget < 5000 $/m³"
```

**Résultat correct :**
```
🌲 Fournisseur : Ghana Timber Co. Ltd.
📍 Localisation : Accra, Ghana
💰 Prix : 4800 $/m³
📦 Délai : 3 semaines
🏅 Certification : FSC (valide jusqu'en 2027)
⭐ Note : 4.2/5
```

**Test :** `scripts/check_supplier_match.py` — 15 requêtes de matching.

---

## R3 — Logistique et prix

- Le prix total inclut : coût du bois, transport maritime, assurance, douane EUDR.
- Une estimation de prix doit toujours indiquer : HT, TVA, total TTC, délai.
- Aucun prix n'est garanti sans confirmation du fournisseur.

**Exemple d'entrée :**
```
"Quel est le prix total pour 10 m³ de bois d'iroko du Liberia vers Rotterdam ?"
```

**Résultat correct :**
```
🌲 Bois : Iroko, Liberia
📦 Quantité : 10 m³
💰 Prix HT : 8 500 $ (850 $/m³)
🚢 Transport maritime : 1 200 $
🛡️ Assurance : 300 $
🇪🇺 Douane EUDR : 200 $
💵 Total HT : 10 200 $
🇪🇺 TVA (21%) : 2 142 $
💶 Total TTC : 12 342 $
⏱️ Délai estimé : 4-6 semaines
⚠️ Prix non garanti — confirmation fournisseur requise
```

**Test :** `scripts/check_pricing.py` — 12 calculs de prix.

---

## R4 — Sécurité et audit

- Aucune donnée personnelle (email, téléphone, nom) n'est envoyée au LLM.
- Toutes les requêtes et réponses sont auditlogguées (qui, quoi, quand, coût).
- Les clés API sont stockées en hash SHA-256 uniquement.
- Un utilisateur ne peut voir que ses propres requêtes et son propre wallet.

**Test :** `scripts/check_audit.py` — vérification que aucun PII ne apparaît dans les logs.

---

## R5 — Limites du système

- Le système ne donne que des recommandations, jamais de conseil juridique contraignant.
- Une réponse "non conforme" doit toujours être revue par un humain avant décision d'import.
- Les données satellite et les certifications fournisseurs peuvent être obsolètes (délai jusqu'à 7 jours).

**Test :** Aucun test automatisé — revue humaine requise.
