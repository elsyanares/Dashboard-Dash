"""
pages/home.py — CRU RSPON · Home (choose module)
Route: /
"""
import dash
from dash import html, dcc, Input, Output, callback
from auth import is_logged_in, get_session, logout_user

dash.register_page(__name__, path="/", title="CRU RSPON Dashboard")


def layout():
    if not is_logged_in():
        return dcc.Location(href="/login", id="redir-home")

    sess = get_session()

    return html.Div([
        # Minimal top bar
        html.Div([
            html.Div([
                html.Span("CRU RSPON", style={"fontFamily": "DM Serif Display, serif",
                                               "fontSize": "16px", "color": "#111827"}),
            ]),
            html.Div([
                html.Span(sess["username"], style={"fontSize": "13px", "color": "#6b7280",
                                                    "marginRight": "16px"}),
                html.Button("Keluar", id="home-logout-btn", n_clicks=0,
                            style={"fontSize": "12px", "padding": "6px 14px",
                                   "background": "transparent", "border": "1px solid #d0d8e4",
                                   "borderRadius": "6px", "cursor": "pointer",
                                   "color": "#6b7280"}),
            ]),
        ], style={"display": "flex", "justifyContent": "space-between", "alignItems": "center",
                  "padding": "16px 32px", "borderBottom": "1px solid #e4e9f0",
                  "background": "white"}),

        # Main content
        html.Div([
            html.Div("R", className="home-logo",
                     style={"fontFamily": "DM Serif Display, serif",
                            "fontSize": "28px", "color": "white", "fontWeight": "400"}),

            html.H1("Dashboard Penelitian Klinik", className="home-title"),
            html.P([
                "Selamat datang, ",
                html.Strong(sess["username"], style={"color": "#0891b2"}),
                " — pilih modul yang ingin diakses",
            ], className="home-sub"),

            html.Div([
                html.A([
                    html.Div("M", className="menu-badge",
                             style={"fontFamily": "DM Serif Display, serif",
                                    "fontSize": "22px", "color": "#0e7490", "fontWeight": "400"}),
                    html.Div("Monitoring Penelitian", className="menu-title"),
                    html.Div("Pantau status, progres, dan TAT seluruh penelitian klinik",
                             className="menu-desc"),
                ], href="/monitoring", className="menu-card mon"),

                html.A([
                    html.Div("D", className="menu-badge",
                             style={"fontFamily": "DM Serif Display, serif",
                                    "fontSize": "22px", "color": "#be123c", "fontWeight": "400"}),
                    html.Div("Registry & Data", className="menu-title"),
                    html.Div("Eksplorasi data registry langsung dari REDCap dengan visualisasi interaktif",
                             className="menu-desc"),
                ], href="/registry", className="menu-card reg"),
            ], className="home-grid"),
        ], className="home-wrap"),

        dcc.Location(id="home-logout-loc", refresh=True),
    ])


@callback(
    Output("home-logout-loc", "href"),
    Input("home-logout-btn",  "n_clicks"),
    prevent_initial_call=True,
)
def handle_logout(n):
    if n:
        logout_user()
        return "/login"
    return dash.no_update