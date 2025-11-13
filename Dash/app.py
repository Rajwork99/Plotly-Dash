# ===============================
# Phase E2 - Real-Time Streaming Dashboard
# ===============================

from dash import Dash, dcc, html, Input, Output
import plotly.express as px
import pandas as pd

# ---------------------------
# Step 1: Load Dataset
# ---------------------------
df = px.data.gapminder()

# ---------------------------
# Step 2: Initialize Dash App
# ---------------------------
app = Dash(__name__)

# ---------------------------
# Step 3: Define Layout
# ---------------------------
app.layout = html.Div([
    html.H2("🌍 Real-Time GDP Streaming Dashboard"),
    
    html.P("This simulates live GDP data updates using dcc.Interval"),
    
    # Interval triggers update every 2 seconds (2000 ms)
    dcc.Interval(
        id='interval-update',
        interval=2000,  # 2000 milliseconds = 2 seconds
        n_intervals=0
    ),

    # Graph for visualization
    dcc.Graph(id='live-graph'),

    html.Div(id='update-info', style={'marginTop': '10px', 'fontWeight': 'bold'})
], style={'padding': '30px', 'fontFamily': 'Arial'})

# ---------------------------
# Step 4: Define Callback
# ---------------------------
@app.callback(
    Output('live-graph', 'figure'),
    Output('update-info', 'children'),
    Input('interval-update', 'n_intervals')
)
def update_graph(n):
    """
    Every 2 seconds, update graph with data from a different year.
    Cycles through 1952 to 2007 repeatedly.
    """
    # Cycle through years (there are 12 unique years in dataset)
    year_list = sorted(df['year'].unique())
    year = year_list[n % len(year_list)]

    # Filter dataset for that year
    df_year = df[df['year'] == year]

    # Create a bar chart
    fig = px.bar(
        df_year,
        x='country',
        y='gdpPercap',
        color='continent',
        title=f"GDP Per Capita by Country — Year: {year}"
    )

    # Enhance visualization
    fig.update_layout(
        xaxis_title="Country",
        yaxis_title="GDP Per Capita",
        template="plotly_white",
        transition_duration=500
    )

    return fig, f"Last updated for year: {year}"

# ---------------------------
# Step 5: Run App
# ---------------------------
if __name__ == '__main__':
    app.run(debug=True)
