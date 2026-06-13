# --- Image Docker du frontend React (mode développement avec Vite) ---
FROM node:20-alpine

WORKDIR /app

# On installe d'abord les dépendances (cache Docker tant que package.json ne change pas).
COPY package.json ./
RUN npm install

# Puis on copie le reste du code.
COPY . .

# Port du serveur de développement Vite.
EXPOSE 5173

# Démarre Vite en écoutant sur toutes les interfaces (accessible hors du conteneur).
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
