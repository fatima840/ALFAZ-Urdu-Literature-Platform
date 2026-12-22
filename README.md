# ALFAZ (الفاظ) — Urdu Literature Learning Prototype

ALFAZ is a web-based Urdu literature learning prototype designed to promote Urdu literature among Gen Z and Alpha audiences. It provides an interactive platform for exploring Urdu poetry, poets, and literature through multiple language modes.

The application uses a lightweight Python HTTP server to serve the website from `index.html`.

## Tech Stack

- **Python 3** — Standard library (`http.server`)
- **HTML5**
- **CSS3**
- **JavaScript**
- **Browser LocalStorage** — Saving interface preferences and user state

## Features

- Welcome page and interactive website navigation
- Three language modes: English, Roman Urdu, and Urdu
- Language preference saved in browser LocalStorage
- Urdu poetry and poet-related learning sections
- AI Ustaad interface
- Community interface
- Poet-following functionality
- Dark mode styling
- Responsive web interface

## Requirements

- Python 3.8 or newer
- A modern web browser
- Internet connection for Google Fonts

No third-party Python packages are required.

## Run Locally

1. Clone or download this repository.
2. Open the project folder in VS Code or a terminal.
3. Run the following command:

```bash
python app.py
```

On macOS/Linux, use:

```bash
python3 app.py
```

4. Open your browser and visit:

```text
http://localhost:8000
```

5. To stop the server, press `Ctrl + C` in the terminal.

If port 8000 is already in use, run:

```bash
python app.py 8080
```

Then visit:

```text
http://localhost:8080
```

You can also open `index.html` directly in a browser for a static preview.

## Repository Structure

```text
ALFAZ-Urdu-Literature-Platform/
├── app.py
├── index.html
├── README.md
├── .gitignore
└── screenshots/
    ├── .gitkeep
    ├── welcome-page.png
    ├── home-dashboard.png
    ├── discover-page.png
    ├── poets-page.png
    ├── urdu-interface.png
    ├── Roman-interface.png
    └── dark-mode.png
```

## Screenshots

The following screenshots demonstrate the ALFAZ platform interface and its key features.

### 1. Welcome Page

![Welcome Page](screenshots/welcome-page.png)

### 2. Home Dashboard

![Home Dashboard](screenshots/home-dashboard.png)

### 3. Discover Page

![Discover Page](screenshots/discover-page.png)

### 4. Poets Page

![Poets Page](screenshots/poets-page.png)

### 5. Urdu Interface

![Urdu Interface](screenshots/urdu-interface.png)

### 6. Roman Urdu Interface

![Roman Urdu Interface](screenshots/Roman-interface.png)

### 7. Dark Mode

![Dark Mode](screenshots/dark-mode.png)

## Project Status

**Prototype / Academic Project**

## Author

**Fatima Khan**
