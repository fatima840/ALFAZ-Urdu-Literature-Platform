# ALFAZ (الفاظ) — Urdu Literature Learning Prototype

ALFAZ is a web-based Urdu literature learning prototype. The supplied implementation uses a small Python standard-library HTTP server to serve the website from `index.html`.

## Tech stack
- Python 3 (standard library: `http.server`)
- HTML
- CSS
- JavaScript
- Browser `localStorage` for saved interface state

## Features documented for this prototype
- Welcome page and website navigation
- English, Roman Urdu, and Urdu language modes
- Language preference saved in browser storage
- Poetry and poet-related learning sections
- AI Ustaad interface
- Community interface
- Poet-following state saved in browser storage
- Dark-mode styling

These feature descriptions follow the supplied project documentation and code. Keep them aligned with the actual version you publish.

## Requirements
- Python 3.8 or newer
- A modern web browser
- Internet connection for Google Fonts

No third-party Python packages are required.

## Run locally

1. Clone or download this repository.
2. Open the folder in VS Code or a terminal.
3. Run:

   ```bash
   python app.py
   ```

   On macOS/Linux, use `python3 app.py` if needed.

4. Open http://localhost:8000 in your browser.
5. Stop the server with `Ctrl+C` in the terminal.

If port 8000 is busy, run:

```bash
python app.py 8080
```

Then open http://localhost:8080.

You can also open `index.html` directly in a browser for a static preview.

## Repository structure

```text
ALFAZ-Urdu-Literature-Platform/
├── app.py
├── index.html
├── README.md
├── .gitignore
└── screenshots/
    └── README.md
```

## Screenshots
Add genuine screenshots of the running application to `screenshots/`. Suggested captures:
- Welcome page
- Home page in English
- Urdu language mode
- Roman Urdu language mode
- Dark mode
- Poet or learning section

Do not present mockups as screenshots of the working application.

## Project status
Prototype / academic project.

## Author
Fatima Khan
