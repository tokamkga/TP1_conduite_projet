from flask import Flask, render_template_string
import datetime

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="fr">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>DockerApp — Mon Projet</title>
  <link href="https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet"/>
  <style>
    :root {
      --bg: #0a0a0f;
      --surface: #111118;
      --accent: #00e5ff;
      --accent2: #7c3aed;
      --text: #e8e8f0;
      --muted: #6b6b80;
      --border: rgba(0,229,255,0.15);
      --glow: 0 0 40px rgba(0,229,255,0.25);
    }
    * { margin: 0; padding: 0; box-sizing: border-box; }
    body {
      background: var(--bg);
      color: var(--text);
      font-family: 'Space Mono', monospace;
      min-height: 100vh;
      overflow-x: hidden;
    }
    /* Animated grid background */
    body::before {
      content: '';
      position: fixed; inset: 0;
      background-image:
        linear-gradient(rgba(0,229,255,0.03) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,229,255,0.03) 1px, transparent 1px);
      background-size: 60px 60px;
      pointer-events: none;
      z-index: 0;
    }
    .orb {
      position: fixed;
      border-radius: 50%;
      filter: blur(80px);
      opacity: 0.18;
      pointer-events: none;
      z-index: 0;
    }
    .orb-1 { width: 500px; height: 500px; background: var(--accent); top: -200px; right: -100px; animation: drift 8s ease-in-out infinite alternate; }
    .orb-2 { width: 400px; height: 400px; background: var(--accent2); bottom: -150px; left: -100px; animation: drift 10s ease-in-out infinite alternate-reverse; }
    @keyframes drift { from { transform: translate(0,0); } to { transform: translate(40px, 30px); } }

    main {
      position: relative; z-index: 1;
      display: flex; flex-direction: column; align-items: center;
      justify-content: center; min-height: 100vh;
      padding: 2rem;
    }
    .badge {
      display: inline-flex; align-items: center; gap: 0.5rem;
      background: rgba(0,229,255,0.08);
      border: 1px solid var(--border);
      border-radius: 99px;
      padding: 0.4rem 1rem;
      font-size: 0.75rem;
      color: var(--accent);
      letter-spacing: 0.15em;
      text-transform: uppercase;
      margin-bottom: 2rem;
      animation: fadeDown 0.6s ease both;
    }
    .badge-dot { width: 6px; height: 6px; background: var(--accent); border-radius: 50%; animation: pulse 1.5s infinite; }
    @keyframes pulse { 0%,100% { opacity:1; transform:scale(1); } 50% { opacity:0.4; transform:scale(1.4); } }

    .card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 24px;
      padding: 3rem 3.5rem;
      max-width: 680px; width: 100%;
      box-shadow: var(--glow), 0 0 0 1px rgba(255,255,255,0.03) inset;
      animation: fadeUp 0.7s ease both 0.1s;
    }
    @keyframes fadeUp { from { opacity:0; transform:translateY(30px); } to { opacity:1; transform:translateY(0); } }
    @keyframes fadeDown { from { opacity:0; transform:translateY(-10px); } to { opacity:1; transform:translateY(0); } }

    .logo-row {
      display: flex; align-items: center; gap: 1rem;
      margin-bottom: 2rem;
    }
    .docker-icon {
      width: 48px; height: 48px;
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      border-radius: 12px;
      display: flex; align-items: center; justify-content: center;
      font-size: 1.5rem;
      flex-shrink: 0;
      box-shadow: 0 0 20px rgba(0,229,255,0.3);
    }
    .logo-text { font-family: 'Syne', sans-serif; font-size: 1rem; font-weight: 700; color: var(--muted); letter-spacing: 0.05em; }

    h1 {
      font-family: 'Syne', sans-serif;
      font-size: clamp(1.8rem, 5vw, 2.6rem);
      font-weight: 800;
      line-height: 1.15;
      margin-bottom: 1rem;
      letter-spacing: -0.02em;
    }
    h1 span {
      background: linear-gradient(90deg, var(--accent), var(--accent2));
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      background-clip: text;
    }
    .subtitle {
      color: var(--muted);
      font-size: 0.85rem;
      line-height: 1.8;
      margin-bottom: 2.5rem;
    }

    .stats-row {
      display: grid; grid-template-columns: repeat(3, 1fr);
      gap: 1rem; margin-bottom: 2.5rem;
    }
    .stat-box {
      background: rgba(255,255,255,0.03);
      border: 1px solid rgba(255,255,255,0.06);
      border-radius: 12px;
      padding: 1rem;
      text-align: center;
      transition: border-color 0.2s;
    }
    .stat-box:hover { border-color: var(--border); }
    .stat-val { font-family: 'Syne', sans-serif; font-size: 1.4rem; font-weight: 800; color: var(--accent); }
    .stat-lbl { font-size: 0.65rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.1em; margin-top: 0.2rem; }

    .divider { height: 1px; background: var(--border); margin: 0 0 2rem; }

    .info-grid { display: grid; gap: 0.75rem; margin-bottom: 2rem; }
    .info-row {
      display: flex; align-items: center; gap: 1rem;
      background: rgba(255,255,255,0.02);
      border: 1px solid rgba(255,255,255,0.04);
      border-radius: 10px; padding: 0.75rem 1rem;
    }
    .info-icon { font-size: 1rem; width: 28px; text-align: center; flex-shrink: 0; }
    .info-content { flex: 1; }
    .info-label { font-size: 0.65rem; color: var(--muted); text-transform: uppercase; letter-spacing: 0.1em; }
    .info-value { font-size: 0.85rem; color: var(--text); margin-top: 0.15rem; }

    .btn {
      display: inline-flex; align-items: center; gap: 0.6rem;
      background: linear-gradient(135deg, var(--accent), var(--accent2));
      color: #000; font-family: 'Syne', sans-serif; font-weight: 700;
      font-size: 0.85rem; letter-spacing: 0.05em;
      padding: 0.75rem 1.5rem;
      border-radius: 10px; border: none; cursor: pointer;
      transition: opacity 0.2s, transform 0.2s;
      text-decoration: none;
    }
    .btn:hover { opacity: 0.85; transform: translateY(-2px); }

    footer {
      position: relative; z-index: 1;
      text-align: center; color: var(--muted);
      font-size: 0.7rem; padding: 2rem;
      letter-spacing: 0.05em;
    }
  </style>
</head>
<body>
  <div class="orb orb-1"></div>
  <div class="orb orb-2"></div>

  <main>
    <div class="badge">
      <span class="badge-dot"></span>
      Application en ligne &nbsp;·&nbsp; Port 5000
    </div>

    <div class="card">
      <div class="logo-row">
        <div class="docker-icon">🐳</div>
        <div>
          <div class="logo-text">DOCKER · FLASK · PYTHON 3.9</div>
        </div>
      </div>

      <h1>Bonjour à tous,<br/><span>Docker App</span></h1>
      <p class="subtitle">
        Ceci est une application Flask conteneurisée avec Docker.<br/>
        Déployée par <strong style="color:var(--text)">TOKAM</strong> dans le cadre du TP Docker — Keyce Informatique.
      </p>

      <div class="stats-row">
        <div class="stat-box">
          <div class="stat-val">3.9</div>
          <div class="stat-lbl">Python</div>
        </div>
        <div class="stat-box">
          <div class="stat-val">3.x</div>
          <div class="stat-lbl">Flask</div>
        </div>
        <div class="stat-box">
          <div class="stat-val">5000</div>
          <div class="stat-lbl">Port</div>
        </div>
      </div>

      <div class="divider"></div>

      <div class="info-grid">
        <div class="info-row">
          <div class="info-icon">📦</div>
          <div class="info-content">
            <div class="info-label">Image</div>
            <div class="info-value">TOKAM-flask-app:latest</div>
          </div>
        </div>
        <div class="info-row">
          <div class="info-icon">🕒</div>
          <div class="info-content">
            <div class="info-label">Démarré le</div>
            <div class="info-value">{{ now }}</div>
          </div>
        </div>
        <div class="info-row">
          <div class="info-icon">🌐</div>
          <div class="info-content">
            <div class="info-label">Host</div>
            <div class="info-value">0.0.0.0:5000</div>
          </div>
        </div>
      </div>

      <a class="btn" href="https://hub.docker.com" target="_blank">
        🚀 Voir sur DockerHub
      </a>
    </div>
  </main>

  <footer>
    © {{ year }} · Keyce Informatique &amp; IA · Projet Docker TP1
  </footer>
</body>
</html>
"""

@app.route('/')
def home():
    now = datetime.datetime.now().strftime("%d/%m/%Y à %H:%M:%S")
    year = datetime.datetime.now().year
    return render_template_string(HTML_TEMPLATE, now=now, year=year)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)
