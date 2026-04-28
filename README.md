# CRU RSPON — Plotly Dash Migration Guide

## Struktur Project

```
cru_dashboard/
├── app.py                  # Entry point Dash
├── auth.py                 # Login / session management (Flask)
├── utils.py                # Shared utilities (ported dari Streamlit)
├── requirements.txt
├── projects.json           # Data penelitian (sama seperti sebelumnya)
├── config_proyek.json      # REDCap config (sama)
├── logo CRU RSPON 2025.png
│
├── assets/
│   └── style.css           # CSS global (Dash auto-load dari folder ini)
│
├── layouts/
│   └── sidebar.py          # Reusable sidebar component
│
└── pages/                  # Dash pages (auto-routing)
    ├── login.py            # /login
    ├── monitoring.py       # /monitoring
    ├── detail.py           # /monitoring/detail/<pid>
    ├── form.py             # /monitoring/tambah & /monitoring/edit/<pid>
    └── registry.py         # /registry
```

## Cara Install & Jalankan

```bash
# 1. Buat virtual environment
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Copy file dari project Streamlit lama:
#    - projects.json
#    - config_proyek.json
#    - logo CRU RSPON 2025.png
#    - pages/*.py (alzheimer, stroke_gwas, dll — perlu dikonversi)

# 4. Jalankan
python app.py

# Buka: http://localhost:8050
```

## Deploy ke Render (Gratis)

```bash
# Buat file Procfile:
echo "web: gunicorn app:server" > Procfile

# Push ke GitHub, lalu:
# 1. Buka render.com → New Web Service
# 2. Connect repo GitHub
# 3. Build Command: pip install -r requirements.txt
# 4. Start Command: gunicorn app:server
# 5. Deploy!
```

## Perbedaan Utama vs Streamlit

| Fitur | Streamlit | Dash |
|-------|-----------|------|
| Re-render | Seluruh halaman | Hanya komponen yang berubah |
| Session/Login | session_state (sering conflict) | Flask session (proper) |
| CSS | Di-override Streamlit | Bebas, tidak di-override |
| URL routing | Tidak ada | /login /monitoring /detail/pid |
| Multi-user | Sering conflict | Proper, setiap user isolated |
| Callback | Rerun seluruh script | Targeted callback per komponen |

## File yang Perlu Dikonversi dari pages/*.py Streamlit

File-file berikut masih perlu dikonversi dari Streamlit ke Dash:
- pages/alzheimer.py
- pages/gp2_registry.py  
- pages/neuroprecise.py
- pages/project_registry.py
- pages/semaglutide.py
- pages/stroke_gwas.py
- pages/tumor.py

Gunakan pola yang sama dengan pages/monitoring.py:
- Ganti `st.` dengan `html.` / `dcc.`
- Pindahkan logika ke `@callback`
- Return layout dari fungsi `layout()`
