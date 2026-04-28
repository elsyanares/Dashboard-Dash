"""
app.py — CRU RSPON · Plotly Dash Entry Point
"""
import dash
from dash import html

app = dash.Dash(
    __name__,
    use_pages=True,
    suppress_callback_exceptions=True,
    title="CRU RSPON Dashboard",
    update_title=None,
    meta_tags=[{"name": "viewport", "content": "width=device-width, initial-scale=1"}],
)
server = app.server
server.secret_key = "cru-rspon-2025-secret-change-in-production"

# WAJIB pakai dash.page_container — bukan html.Div biasa
app.layout = dash.page_container

if __name__ == "__main__":
    app.run(debug=True, port=8050)