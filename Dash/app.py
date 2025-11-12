# Import Dash
from dash import Dash, html, dcc

# Create the app
app = Dash(__name__)

# Define layout (UI)
app.layout = html.Div([
    html.H1("Hello Dash! 🚀"),
    html.P("This is your first Dash web app."),
    dcc.Graph(
        figure = {
            'data': [
                {'x': [1, 2, 3], 'y': [4, 1, 2], 'type': 'bar', 'name': 'Demo'}
            ],
            'layout': {'title': 'Basic Bar Chart'}
        }
    )
])

# Run server
if __name__ == '__main__':
    app.run(debug=True)
