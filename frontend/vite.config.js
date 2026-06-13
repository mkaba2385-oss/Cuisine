import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import { VitePWA } from 'vite-plugin-pwa'

// Configuration de Vite (outil de build/dev du frontend React).
export default defineConfig({
  plugins: [
    react(),
    // Transforme l'app en PWA : génère le manifeste + un service worker,
    // et injecte automatiquement l'enregistrement du service worker.
    VitePWA({
      registerType: 'autoUpdate',          // met à jour le service worker automatiquement
      includeAssets: ['apple-touch-icon.png'],
      manifest: {
        name: 'CuisineEnsemble',
        short_name: 'Cuisine',
        description: 'Plateforme de repas partagés de quartier',
        lang: 'fr',
        theme_color: '#fd7e14',
        background_color: '#ffffff',
        display: 'standalone',             // s'ouvre comme une vraie app (sans barre d'URL)
        start_url: '/',
        icons: [
          { src: 'pwa-192x192.png', sizes: '192x192', type: 'image/png' },
          { src: 'pwa-512x512.png', sizes: '512x512', type: 'image/png' },
          // "maskable" : icône adaptable aux formes d'icônes Android.
          { src: 'pwa-512x512.png', sizes: '512x512', type: 'image/png', purpose: 'maskable' },
        ],
      },
      // Active le service worker aussi en mode développement (pour vérifier
      // l'installabilité sans build de production).
      devOptions: { enabled: true },
    }),
  ],
  server: {
    host: true,
    port: 5173,
    watch: { usePolling: true },
  },
})
