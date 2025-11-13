import dash
import dash_html_components as html

external_stylesheets = [
    "https://stackpath.bootstrapcdn.com/bootstrap/4.5.2/css/bootstrap.min.css",
    "https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css"
]

app = dash.Dash(__name__, external_stylesheets=external_stylesheets)

app.layout = html.Div([
    html.H2("External CSS Demo", className="text-center text-success mt-4"),
    html.I(className="fas fa-chart-line fa-3x text-primary")
])

if __name__ == '__main__':
    app.run(debug=True)
