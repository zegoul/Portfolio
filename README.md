# Lakshay Battu — Portfolio V5.8

Static HTML/CSS/JavaScript website. No npm dependencies or build step.

## Local preview
Open index.html, or run `python -m http.server 8000` from this folder and visit http://localhost:8000.

## Deploy to Vercel
1. Extract this ZIP and push the contents of this folder to a GitHub repository (index.html must be at the repository root).
2. In Vercel, choose Add New > Project and import the repository.
3. Select Other as Framework Preset. Leave Build Command and Output Directory unset (static root). No environment variables are required.
4. Deploy.

## Files
- index.html: page content and semantic structure
- css/styles.css: original visual theme and animation styles
- css/responsive.css: device-specific layout and accessibility overrides
- js/navigation.js: scroll progress, adaptive dock, reveal and cursor
- js/animations.js: ambient canvas and card interactions
- assets/resume.pdf: downloadable CV
- vercel.json: static URL settings

Google Fonts is optional at runtime; system fallback fonts are included. The CV contains a phone number; review before public deployment. Project links/screenshots can be added later. No analytics or backend is included.

## Fading Colors game setup (required before deployment)
The game repository could not be downloaded in the preparation environment. Run `python scripts/install-game.py` on your computer with internet access before uploading to GitHub. This downloads the original game and assets into `game/`. Until then the game link displays a placeholder. Test via `python -m http.server 8000`. The portfolio disables the game link on mobile and non-Chrome browsers; the installer also adds a direct-entry browser guard. Browser detection is best effort.
