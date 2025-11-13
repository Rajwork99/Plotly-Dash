from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    html.H2("Custom Styled Dashboard", className="text-center"),
    html.Button("Click Me", className="custom-btn")
])

if __name__ == "__main__":
    app.run(debug=True)
