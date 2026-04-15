# 📦 TP Docker, CI/CD & DevOps — Keyce Informatique
**Auteur :** MON_NOM  
**Cours :** Conduite de Projet (Agile, DevOps, Kanban)  
**École :** Keyce Informatique & IA

---

## 📁 Structure du dépôt

```
mon-repo/
├── app.py                        # Application Flask
├── requirements.txt              # Dépendances Python
├── Dockerfile                    # Image Docker
├── historique_commandes.txt      # Commandes TP1
├── jenkins/
│   ├── Jenkinsfile               # Pipeline CI/CD (TP2)
│   └── capture_pipeline.png      # Capture du pipeline
├── captures/
│   └── app_web.png               # Capture de l'application
└── README.md
```

---

## 🐳 TP1 — Docker

### Étapes

```bash
# 1. Construire l'image
docker build -t mon_nom-flask-app .

# 2. Lancer le conteneur
docker run -d -p 5000:5000 --name mon_nom-flask-container mon_nom-flask-app

# 3. Accéder à l'application
# → http://localhost:5000

# 4. Pousser sur DockerHub
docker tag mon_nom-flask-app mon_nom_dockerhub/mon_nom-flask-app:latest
docker push mon_nom_dockerhub/mon_nom-flask-app:latest
```

🔗 **Image DockerHub :** `https://hub.docker.com/r/mon_nom_dockerhub/mon_nom-flask-app`

---

## 🔄 TP2 — CI/CD Jenkins

### Pipeline : 3 étapes

| Étape | Description |
|-------|-------------|
| **Clonage** | Clone `app.py` et `requirements.txt` depuis GitHub |
| **Image** | Construit et tague l'image Docker |
| **Publication** | Pousse l'image sur DockerHub |

### Prérequis Jenkins
1. Plugin **Docker Pipeline** installé
2. Credentials DockerHub ajoutés dans Jenkins (`dockerhub-credentials`)
3. Docker installé sur l'agent Jenkins

---

## 🌐 TP3 — Docker Compose (Pritunl VPN)

### Prérequis
```bash
# Vérifier le module tun
lsmod | grep tun

# Si absent, l'activer
sudo modprobe tun
```

### Lancement
```bash
cd pritunl-vpn/
docker compose up -d

# Vérifier les services
docker compose ps

# Voir les logs
docker compose logs -f

# Arrêter
docker compose down
```

### Accès à l'interface Pritunl
- URL : `https://localhost`
- Récupérer le mot de passe initial :
  ```bash
  docker exec pritunl-server pritunl default-password
  ```

---

## 📋 TP4 — Trello / Jira

- Projet planifié dans **Trello** et **Jira**
- Utilisateur invité : `thomslegeni@gmail.com`
- Titre du projet : **MON_NOM — Projet DevOps**
