# PrédiCare IA : front-end Angular

Interface web de PrédiCare IA (Angular 22 + Angular Material), connectée à l'API FastAPI.

## Lancer le projet

```bash
npm install
ng serve          # http://localhost:4200
```

L'API doit tourner en parallèle (par défaut sur `http://localhost:8000`) :

```bash
uvicorn app.main:app --reload
```

Si l'API utilise une autre adresse, modifiez `src/app/config/api.config.ts`.
Côté FastAPI, le `CORSMiddleware` doit autoriser `http://localhost:4200`.

## Structure

```
src/app/
├── config/api.config.ts          adresse de l'API
├── models/api.models.ts          types des réponses de l'API
├── services/api.service.ts       tous les appels HTTP + messages d'erreur
├── services/suivi-analyses.service.ts   identifiants des analyses faites dans ce navigateur
└── pages/
    ├── accueil/                  page d'accueil
    ├── formulaire/               analyse en 3 étapes (/analyse)
    ├── resultat/                 résultat d'une analyse (/resultat/:id)
    └── historique/               liste des anciens résultats (/historique)
public/images/                    logo.png, cellule.png, pharma.png
```

## Parcours

1. `/` : page d'accueil, le bouton « Analyser mes données » ouvre `/analyse`.
2. `/analyse` : profil, antécédents, mesures. Un document PDF ou image peut préremplir les valeurs
   (`POST /documents/extraire`). À la fin : enregistrement, validation puis analyse
   (`POST /donnees`, `POST /donnees/{id}/valider`, `POST /analyses/{id}`).
3. `/resultat/:id` : classe estimée, probabilités et données utilisées
   (`GET /analyses/historique/{id}`, `GET /donnees/{id}`).
4. `/historique` : liste des analyses déjà réalisées dans ce navigateur (20 maximum, la plus récente en premier).
   Seuls les identifiants sont gardés dans le `localStorage` ; les valeurs sont relues depuis l'API.

## Commandes utiles

```bash
ng build          # build de production
ng test           # tests unitaires (Vitest)
```
