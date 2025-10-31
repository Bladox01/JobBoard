
# API Flask - Gestion des Utilisateurs, Entreprises, Annonces et Candidatures

Cette API fournit des endpoints pour gérer les utilisateurs, les entreprises, les annonces et les candidatures.  
Elle utilise Flask et applique différents niveaux de permissions via des middlewares (`token_required`, `admin_required`, `owner_required`).

---

## 📦 Routes et Fonctionnement

### 1. Utilisateurs (`/users`)

#### Routes publiques
- **Créer un utilisateur**
```http
POST /users
Body:
{
  "lastname": "Dupont",
  "firstname": "Jean",
  "username": "jdupont",
  "password": "secret",
  "email": "jean@example.com"
}
```
- **Connexion**
```http
POST /users/login
Body:
{
  "username": "jdupont",
  "password": "secret"
}
```

#### Routes protégées
- **Récupérer tous les utilisateurs (admin uniquement)**
```http
GET /users
```
- **Récupérer un utilisateur par ID (propriétaire requis)**
```http
GET /users/<user_id>
```
- **Récupérer son propre profil**
```http
GET /users/me
```
- **Rechercher un utilisateur par champ**
```http
GET /users/firstname/<firstname>
GET /users/lastname/<lastname>
GET /users/username/<username>
GET /users/email/<email>
GET /users/phone/<phone>
```
- **Mettre à jour un utilisateur (propriétaire requis)**
```http
PUT /users/<id>
Body: { ...champs à mettre à jour... }
```

---

### 2. Entreprises (`/companies`)

#### Routes publiques
- **Liste des entreprises**
```http
GET /companies
```
- **Récupérer une entreprise par ID**
```http
GET /companies/<company_id>
```
- **Rechercher par nom**
```http
GET /companies/name/<name>
```

#### Routes admin
- **Créer une entreprise**
```http
POST /companies
Body: { "name": "Google", "email": "contact@google.com" }
```
- **Mettre à jour une entreprise**
```http
PUT /companies/<company_id>
Body: { "name": "Google Inc." }
```
- **Supprimer une entreprise**
```http
DELETE /companies/<company_id>
```

---

### 3. Annonces (`/advertisements`)

#### Routes publiques
- **Toutes les annonces**
```http
GET /advertisements
```
- **Annonce par ID**
```http
GET /advertisements/<ad_id>
```
- **Filtrer les annonces**
```http
GET /advertisements/title/<title>
GET /advertisements/company_id/<company_id>
GET /advertisements/job_type/<job_type>
GET /advertisements/postal_code/<postal_code>
GET /advertisements/education/<education>
GET /advertisements/city/<city>
```
- **Recherche avancée**
```http
POST /advertisements/search
Body:
{
  "job_type": "Full-time",
  "city": "Paris",
  "education": "Bachelor Degree",
  "min_salary": 40000,
  "max_salary": 60000
}
```

#### Routes admin
- **Créer une annonce**
```http
POST /advertisements
Body:
{
  "title": "Full Stack Developer",
  "description": "Nous recherchons...",
  "company_id": 1,
  "city": "Paris",
  "postal_code": "75001",
  "job_type": "Full-time",
  "education": "Bachelor Degree",
  "salary": 45000.00
}
```
- **Mettre à jour une annonce**
```http
PUT /advertisements/<ad_id>
Body: { ...champs à mettre à jour... }
```
- **Supprimer une annonce**
```http
DELETE /advertisements/<ad_id>
```

---

### 4. Candidatures (`/applications`)

- **Toutes les candidatures**
```http
GET /applications
```
- **Candidature par ID**
```http
GET /applications/<application_id>
```
- **Candidature par utilisateur**
```http
GET /applications/by_user/<user_id>
```
- **Candidature par annonce**
```http
GET /applications/by_advertisement/<advertisement_id>
```
- **Créer une candidature**
```http
POST /applications
Body:
{
  "firstname": "Jean",
  "lastname": "Dupont",
  "email": "jean@example.com",
  "phone": "0601020304",
  "advertisement_id": 1
}
```
- **Mettre à jour une candidature**
```http
PUT /applications/<application_id>
Body: { ...champs à mettre à jour... }
```
- **Supprimer une candidature**
```http
DELETE /applications/<application_id>
```

---

### 🔐 Middlewares

- `token_required` → nécessite un JWT valide pour accéder à la route.  
- `admin_required` → seulement pour les administrateurs.  
- `owner_required` → seulement pour le propriétaire de la ressource.  

### ⚡ Notes

- Les données sont validées avant création ou mise à jour.  
- Les réponses suivent un format JSON standard :
```json
{
  "success": true,
  "data": ...,
  "message": "..."
}
```
- Les erreurs HTTP sont gérées avec codes 400, 401, 404, 409 et 500.
