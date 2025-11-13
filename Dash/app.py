from dash import Dash, html
import dash_bootstrap_components as dbc

# 1. Choose a Bootstrap theme (BOOTSTRAP, CYBORG, LUX, etc.)
app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])   #dbc.themes.CYBORG

# 2. Layout using DBC
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col(html.H1("My Styled Dashboard", className="text-center text-primary mb-4")),
    ]),
    dbc.Row([
        dbc.Col(dbc.Card(
            [dbc.CardHeader("Card 1"), dbc.CardBody("This is card 1.")],
            color="info", inverse=True
        ), width=4),
        dbc.Col(dbc.Card(
            [dbc.CardHeader("Card 2"), dbc.CardBody("This is card 2.")],
            color="success", inverse=True
        ), width=4),
        dbc.Col(dbc.Card(
            [dbc.CardHeader("Card 3"), dbc.CardBody("This is card 3.")],
            color="danger", inverse=True
        ), width=4),
    ]),
])

if __name__ == "__main__":
    app.run(debug=True)
