# HotelBookingPro

Système de gestion de réservation hôtelière développé en Python, dans le cadre du projet POO Avancé (Enseignant : Ibrahima SY).

## Description

HotelBookingPro permet de gérer un hôtel comportant différents types de chambres (Standard, Luxueuse), des clients, et des réservations avec calcul dynamique de tarifs selon la saison. Le projet met en œuvre les concepts avancés de la programmation orientée objet : abstraction, héritage simple et multiple, encapsulation, interfaces, exceptions personnalisées et persistance de données.

## Architecture du projet

```
HotelBookingPro/
│
├── exceptions.py      # Exception personnalisée ChambreNonDisponibleException
├── interfaces.py       # Interface Facturable (contrat de facturation)
├── services.py         # Classe ServiceSpa (spa, petit-déjeuner)
├── chambre.py          # Chambre (abstraite), ChambreStandard, ChambreLuxueuse
├── client.py           # Classe Client (avec id auto-incrémenté)
├── reservation.py      # Classe Reservation (composition + Facturable)
├── hotel.py             # Classe Hotel (agrégation, orchestration)
├── main.py              # Script principal de démonstration
├── reservations.csv     # Fichier généré automatiquement (persistance)
└── README.md
```

### Diagramme des relations

- `Chambre` (classe abstraite) → héritée par `ChambreStandard` et `ChambreLuxueuse`
- `ChambreLuxueuse` hérite aussi de `ServiceSpa` (héritage multiple)
- `Reservation` implémente l'interface `Facturable`
- `Reservation` est composée d'un `Client` et d'une `Chambre` (composition)
- `Hotel` agrège des `Client`, `Chambre` et `Reservation` (agrégation)

## Concepts de POO utilisés

| Concept | Où | Rôle |
|---|---|---|
| Classe abstraite (ABC) | `Chambre` | Empêche l'instanciation directe, force les sous-classes à définir `calculer_prix()` |
| Interface (ABC pure) | `Facturable` | Contrat polymorphe pour tout objet capable de générer une facture |
| Héritage simple | `ChambreStandard(Chambre)` | Spécialisation directe de la classe abstraite |
| Héritage multiple | `ChambreLuxueuse(Chambre, ServiceSpa)` | Combine deux natures indépendantes |
| Encapsulation | Attributs `_xxx` dans `Chambre`, `Reservation` | Protège l'état interne contre les modifications directes |
| Composition | `Reservation` → `Client`, `Chambre` | Dépendance forte et localisée |
| Agrégation | `Hotel` → `chambres`, `clients` | Dépendance faible, cycle de vie indépendant |
| Polymorphisme | `chambre.calculer_prix(...)` | Comportement différent selon le type réel de l'objet |
| Exception personnalisée | `ChambreNonDisponibleException` | Gestion ciblée de l'erreur métier "chambre déjà occupée" |
| Persistance fichier | `Reservation.sauvegarder()`, `Hotel.charger_reservations()` | Écriture/lecture dans `reservations.csv` |

## Prérequis

- Python 3.10 ou supérieur (utilise les annotations de type `list[Chambre]`)
- Aucune dépendance externe : uniquement la bibliothèque standard (`abc`, `csv`, `os`, `datetime`)

## Installation

```bash
git clone <url-du-depot>
cd HotelBookingPro
```

Aucune installation de package n'est nécessaire (pas de `requirements.txt`).

## Exécution

```bash
python3 main.py
```

Sur Windows :
```powershell
python main.py
```

### Exemple de sortie attendue

```
==================================================
  1. Création des chambres
==================================================
Chambre 101 (Standard) ajoutée.
Chambre 201 (Luxueuse) ajoutée.
Services inclus : Spa, Petit-déjeuner

==================================================
  2. Création des clients
==================================================
Client #1 : Ali Ndiaye (ali@mail.com)
Client #2 : Awa Diop (awa@mail.com)

==================================================
  3. Réservation réussie - Chambre Standard, saison haute
==================================================
Réservation confirmée avec succès.
--- FACTURE ---
Client #1 : Ali Ndiaye (ali@mail.com)
Chambre n°101 (Standard)
3 nuit(s), saison haute
Montant total : 360.00 €

==================================================
  5. Tentative de double réservation (doit échouer)
==================================================
✅ Erreur correctement gérée : La chambre n°101 n'est pas disponible.
```

## Fonctionnement de la persistance (reservations.csv)

- Chaque appel à `hotel.reserver(...)` ajoute une ligne dans `reservations.csv` (mode ajout, pas d'écrasement).
- **Important** : si tu relances `main.py` plusieurs fois, le fichier `reservations.csv` s'enrichit à chaque exécution (les mêmes réservations de démonstration s'ajoutent de nouveau). C'est un comportement volontaire de persistance, pas un bug.
- Pour repartir sur une base vide, supprime simplement le fichier avant de relancer :
  ```bash
  rm reservations.csv        # Linux / Mac
  del reservations.csv       # Windows
  ```

## Règles de tarification

| Type de chambre | Règle appliquée |
|---|---|
| ChambreStandard | Prix de base × nombre de nuits, +20% si saison haute |
| ChambreLuxueuse | Prix de base × nombre de nuits + 50€/nuit fixe (indépendant de la saison), spa et petit-déjeuner inclus |

## Gestion des erreurs

Toute tentative de réservation sur une chambre déjà occupée lève une `ChambreNonDisponibleException`, à intercepter ainsi :

```python
from exceptions import ChambreNonDisponibleException

try:
    hotel.reserver(client, chambre, nb_nuits=2, saison="haute")
except ChambreNonDisponibleException as e:
    print(f"Réservation impossible : {e.message}")
```

## Auteur

Projet réalisé dans le cadre du cours de POO Avancé — L2 DSBD.

## Enseignant

Ibrahima SY — GitHub : [@syibrahima31](https://github.com/syibrahima31)
