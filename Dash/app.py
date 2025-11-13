# ===========================
# Phase E1: Data Handling with dcc.Store
# Example: Plotly GDP (Gapminder) dataset
# ===========================

from dash import Dash, dcc, html, Input, Output
import pandas as pd
import plotly.express as px

# ---------------------------
# STEP 1: Load dataset ONCE (outside callbacks)
# ---------------------------
gapminder = px.data.gapminder()

# ---------------------------
# STEP 2: Initialize the Dash app
# ---------------------------
app = Dash(__name__)

# ---------------------------
# STEP 3: Define the layout
# ---------------------------
app.layout = html.Div([
    html.H2("🌍 GDP Data Handling Example using dcc.Store"),

    html.P("Select a Country:"),

    # Store data in client memory (serialized as JSON)
    dcc.Store(
        id='gapminder-store',
        data=gapminder.to_json(date_format='iso', orient='split')
    ),

    dcc.Dropdown(
        id='country-dropdown',
        options=[{'label': c, 'value': c} for c in gapminder['country'].unique()],
        value='India',
        clearable=False,
        style={'width': '50%'}
    ),

    dcc.Graph(id='gdp-graph')
])

# ---------------------------
# STEP 4: Define the callback
# ---------------------------
@app.callback(
    Output('gdp-graph', 'figure'),
    Input('country-dropdown', 'value'),
    Input('gapminder-store', 'data')
)
def update_graph(selected_country, stored_data):
    # Deserialize JSON → DataFrame
    df = pd.read_json(stored_data, orient='split')

    # Filter for selected country
    df_country = df[df['country'] == selected_country]

    # Create line chart
    fig = px.line(
        df_country,
        x='year',
        y='gdpPercap',
        color='continent',
        title=f"GDP Per Capita for {selected_country} (1952–2007)"
    )

    fig.update_layout(
        xaxis_title='Year',
        yaxis_title='GDP Per Capita',
        template='plotly_white'
    )

    return fig

# ---------------------------
# STEP 5: Run the Dash server
# ---------------------------
if __name__ == '__main__':
    app.run(debug=True)
