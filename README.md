# Application Web inwi - Flask MVC

Projet academique Flask avec identite graphique centralisee: authentification, dashboard, recharges, factures, boutique, profil, assistance et notifications.

## Arborescence

```text
project/
├── app.py
├── config.py
├── extensions.py
├── requirements.txt
├── models/
├── routes/
├── controllers/
├── services/
├── templates/
├── static/
│   ├── css/
│   ├── js/
│   └── images/
├── database/
│   └── schema.sql
└── uploads/
```

## Installation

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Base de donnees MySQL

1. Ouvrir MySQL Workbench.
2. Executer `database/schema.sql`.
3. Verifier les variables dans `config.py` ou definir:

```bash
set MYSQL_USER=root
set MYSQL_PASSWORD=votre_mot_de_passe
set MYSQL_HOST=localhost
set MYSQL_PORT=3306
set MYSQL_DATABASE=inwi_web
set APP_NAME=inwi
set APP_LOGO=images/brand-logo.svg
set APP_FAVICON=images/favicon.svg
set PRIMARY_COLOR=#6f2d86
set SECONDARY_COLOR=#ffffff
```

## Lancement

```bash
python app.py
```

Compte de test:

```text
Email: client@demo.ma
Mot de passe: password123
```
