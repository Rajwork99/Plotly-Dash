from dash import Dash, html, dcc, Input, Output
import plotly.express as px

# Load data
df = px.data.gapminder()

# Initialize app
app = Dash(__name__)

# Layout
app.layout = html.Div([
    html.H2("🌍 Interactive Dash Callback Demo"),
    dcc.Dropdown(
        id='continent-dropdown',
        options=[{'label': c, 'value': c} for c in df['continent'].unique()],
        value='Asia'
    ),
    dcc.Graph(id='lifeexp-graph')
])

# Callback: link dropdown to chart
@app.callback(
    Output('lifeexp-graph', 'figure'),
    Input('continent-dropdown', 'value')
)
def update_chart(selected_continent):
    filtered_df = df[df['continent'] == selected_continent]
    fig = px.line(filtered_df, x='year', y='lifeExp', color='country',
                  title=f"Life Expectancy over Time - {selected_continent}")
    return fig

# Run app
if __name__ == '__main__':
    app.run(debug=True)
