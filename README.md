# CA Reconciliation Studio V2.4.3

Static, 100% client-side web app (no backend, no build step required). All data stays in the
user's browser (`localStorage` + `IndexedDB`); nothing is sent to a server.

```
index.html            page markup
src/styles.css        styles
src/app.js            application code
vendor/jszip.min.js   JSZip 3.10.1 (MIT/GPLv3), vendored so no CDN is needed
data/                 OPTIONAL bundled starter dataset (NOT deployed by default)
nginx.conf, Dockerfile, docker-compose.yml, netlify.toml, vercel.json, .github/workflows/pages.yml
```

## Run locally
```bash
python3 -m http.server 8080      # or: npx serve .
# open http://localhost:8080
```
Opening `index.html` via `file://` still works, except the optional bundled-dataset loader.

## Deploy (pick one)
| Target | Command |
|---|---|
| Docker | `docker compose up -d --build` → http://localhost:8080 |
| Netlify | connect repo (publish dir `.`) or `netlify deploy --prod --dir=.` |
| Vercel | `vercel --prod` |
| GitHub Pages | push to `main`; workflow builds `dist/` |
| Any static host / S3 / nginx | `node scripts/build.mjs`, upload `dist/` |

All configs ship a strict Content-Security-Policy, `nosniff`, no-referrer, frame denial and `noindex`.

## IMPORTANT: bundled data
The original single file embedded a backup of **101 CAs / 186 transactions with attachments**.
That is now `data/supplied-backup.zip`, and it is **excluded from every deploy** (`.gitignore`,
`.dockerignore`, `.netlifyignore`, `scripts/build.mjs`). On a normal deploy the app starts empty and the
"Muat data backup bawaan" button is hidden. Users load data via Master upload or *Restore JSON / ZIP*.

To intentionally ship it (private/internal hosting only, behind auth):
`node scripts/build.mjs --with-data`, or remove `data/` from the ignore files.
Never put it on a public URL: it is financial data and anyone with the link could download it.

## Security notes
- No authentication exists in the app. For internal use, put it behind SSO / basic auth / VPN
  (Cloudflare Access, Netlify password, nginx `auth_basic`, etc.).
- Per-browser storage: each user's data lives only in their own browser; use *Backup JSON/ZIP* regularly.

## Deploy on Streamlit (Community Cloud or self-hosted)
`app.py` embeds the app in Streamlit via `components.html` (CSS/JS are inlined automatically).
```bash
pip install -r requirements.txt
streamlit run app.py
```
Streamlit Community Cloud: push the repo to GitHub, choose `app.py` as the main file.
Notes: the app is still 100% client-side (data stays in each user's browser, not on the Streamlit server),
and the optional `data/` starter dataset is not served by Streamlit, so the bundled-data button stays hidden.
