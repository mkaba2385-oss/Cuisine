"""
Script de peuplement (seed) de la base CuisineEnsemble.

But : remplir la base avec des données réalistes (utilisateurs, repas avec
coordonnées variées, inscriptions, messages) pour tester l'application sans tout
saisir à la main.

⚠️ Ce script REMET À ZÉRO les données métier (messages, notes, inscriptions, repas,
utilisateurs) puis insère un jeu de données frais. Idéal pour le développement,
à ne pas exécuter sur des données réelles à conserver.

Lancement (la stack doit tourner) :
    docker compose exec backend python seed.py

Tous les comptes créés ont le mot de passe : password123
"""

from datetime import datetime, timedelta, timezone

from app.database import SessionLocal
from app.models import User, Meal, Registration, Message
from app.security import hash_password

# Date de référence pour fabriquer des repas passés et futurs.
NOW = datetime.now(timezone.utc)
MDP = "password123"  # mot de passe commun à tous les comptes de démonstration


def reset(db):
    """Supprime les données existantes (dans l'ordre des dépendances)."""
    db.query(Message).delete()
    db.query(Registration).delete()
    # Les notes éventuelles aussi (table ratings via le modèle Rating).
    from app.models import Rating
    db.query(Rating).delete()
    db.query(Meal).delete()
    db.query(User).delete()
    db.commit()


def seed():
    db = SessionLocal()
    try:
        reset(db)

        # --- Utilisateurs (localisations et contraintes variées) ---
        users_data = [
            # nom,    email,            lat,      lon,     contraintes
            ("Alice",  "alice@demo.fr",  48.8566,  2.3522, ["végétarien"]),
            ("Bob",    "bob@demo.fr",    48.8606,  2.3376, []),
            ("Carla",  "carla@demo.fr",  45.7640,  4.8357, ["sans gluten"]),
            ("David",  "david@demo.fr",  43.2965,  5.3698, ["halal"]),
            ("Emma",   "emma@demo.fr",   44.8378, -0.5792, ["végétarien", "sans lactose"]),
            ("Farid",  "farid@demo.fr",  50.6292,  3.0573, []),
        ]
        users = {}
        for nom, email, lat, lon, contraintes in users_data:
            u = User(
                nom=nom,
                email=email,
                hashed_password=hash_password(MDP),
                contraintes_alimentaires=contraintes or None,
                latitude=lat,
                longitude=lon,
            )
            db.add(u)
            users[nom] = u
        db.commit()
        for u in users.values():
            db.refresh(u)

        # --- Repas (coordonnées variées + mélange passé / futur) ---
        meals_data = [
            # titre, cuisinier, jours_offset, lat, lon, prix, max, allergènes, régimes, description
            ("Couscous royal maison", "Alice",  3, 48.8566,  2.3522, 12.5, 6, ["gluten"],          ["halal"],                 "Grand couscous convivial, légumes du marché."),
            ("Risotto aux champignons", "Bob",   5, 48.8606,  2.3376, 10.0, 4, ["lactose"],         ["végétarien"],            "Risotto crémeux, parmesan et cèpes."),
            ("Bowl végétarien", "Carla",         7, 45.7640,  4.8357,  9.0, 5, [],                  ["végétarien", "sans gluten"], "Bowl coloré, quinoa, légumes rôtis."),
            ("Tajine d'agneau", "David",         2, 43.2965,  5.3698, 14.0, 8, [],                  ["halal"],                 "Tajine mijoté, abricots et amandes."),
            ("Brunch de quartier", "Emma",      10, 44.8378, -0.5792, 15.0, 6, ["gluten", "oeuf"],  ["végétarien"],            "Brunch généreux le dimanche matin."),
            # Un repas PASSÉ (offset négatif) pour tester la notation.
            ("Soirée raclette", "Alice",        -4, 48.8550,  2.3490, 18.0, 6, ["lactose"],         [],                        "Raclette entre voisins, ambiance chaleureuse."),
        ]
        meals = {}
        for titre, cook, offset, lat, lon, prix, mx, allerg, regimes, desc in meals_data:
            m = Meal(
                titre=titre,
                description=desc,
                date_heure=NOW + timedelta(days=offset, hours=1),
                latitude=lat,
                longitude=lon,
                prix_par_personne=prix,
                nombre_max_convives=mx,
                allergenes=allerg or None,
                regimes_compatibles=regimes or None,
                cuisinier_id=users[cook].id,
            )
            db.add(m)
            meals[titre] = m
        db.commit()
        for m in meals.values():
            db.refresh(m)

        # --- Inscriptions (convives sur des repas) ---
        registrations_data = [
            # repas,                    convives
            ("Couscous royal maison",   ["Bob", "Carla", "David"]),
            ("Risotto aux champignons", ["Alice", "Emma"]),
            ("Tajine d'agneau",         ["Bob", "Farid"]),
            ("Soirée raclette",         ["Bob", "Carla"]),  # repas passé : inscrits réels
        ]
        for titre, convives in registrations_data:
            for nom in convives:
                db.add(Registration(
                    convive_id=users[nom].id,
                    repas_id=meals[titre].id,
                    statut="confirmee",
                ))
        db.commit()

        # --- Messages de chat (sur quelques repas) ---
        messages_data = [
            # repas,                    auteur,   contenu
            ("Couscous royal maison",   "Alice",  "Bonjour à tous ! Rendez-vous à 19h30."),
            ("Couscous royal maison",   "Bob",    "Super, je ramène une bouteille."),
            ("Couscous royal maison",   "Carla",  "J'apporte une salade sans gluten."),
            ("Tajine d'agneau",         "David",  "Le tajine sera prêt vers 20h."),
            ("Tajine d'agneau",         "Farid",  "Parfait, hâte d'y être !"),
            ("Soirée raclette",         "Alice",  "Merci pour cette belle soirée :)"),
        ]
        base_time = NOW - timedelta(hours=2)
        for i, (titre, auteur, contenu) in enumerate(messages_data):
            db.add(Message(
                contenu=contenu,
                # Horodatages croissants pour un fil de discussion ordonné.
                horodatage=base_time + timedelta(minutes=i),
                auteur_id=users[auteur].id,
                repas_id=meals[titre].id,
            ))
        db.commit()

        # --- Récapitulatif ---
        print("Base peuplée avec succès :")
        print(f"  - {db.query(User).count()} utilisateurs")
        print(f"  - {db.query(Meal).count()} repas (coordonnées variées, passés et futurs)")
        print(f"  - {db.query(Registration).count()} inscriptions")
        print(f"  - {db.query(Message).count()} messages")
        print()
        print("Comptes de connexion (mot de passe commun : password123) :")
        for nom, email, *_ in users_data:
            print(f"  - {email}")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
