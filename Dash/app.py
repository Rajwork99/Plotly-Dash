# ===========================
# Stage E2 - Handling Large Datasets
# ===========================

from dash import Dash, dcc, html, Input, Output
from flask_caching import Cache
import pandas as pd
import plotly.express as px
import time

# -------- STEP 1: Load large dataset (simulate) --------
df = px.data.gapminder()
# simulate large data by repetition
df_large = pd.concat([df]*200, ignore_index=True)  # ~170k rows

# -------- STEP 2: Initialize app + cache --------
app = Dash(__name__)
cache = Cache(app.server, config={
    'CACHE_TYPE': 'SimpleCache',    # in-memory; use Redis/Filesystem for production
    'CACHE_DEFAULT_TIMEOUT': 60
})

# -------- STEP 3: Cached data-loading function --------
@cache.memoize()
def get_data():
    """Simulate slow data loading process."""
    time.sleep(2)  # mimic latency
    return df_large.copy()

# -------- STEP 4: Layout --------
app.layout = html.Div([
    html.H3("🚀 Large Dataset Handling with Caching"),
    html.P("Select a Continent to visualize GDP over years:"),
    dcc.Dropdown(
        id='continent-dropdown',
        options=[{'label': c, 'value': c} for c in df_large['continent'].unique()],
        value='Asia',
        style={'width': '40%'}
    ),
    dcc.Graph(id='continent-graph'),
    html.Div(id='load-time')
])

# -------- STEP 5: Callback with cached data --------
@app.callback(
    Output('continent-graph', 'figure'),
    Output('load-time', 'children'),
    Input('continent-dropdown', 'value')
)
def update_chart(continent):
    start = time.time()
    df = get_data()  # comes from cache after first call
    elapsed = time.time() - start

    df_filtered = df[df['continent'] == continent]
    fig = px.line(df_filtered, x='year', y='gdpPercap', color='country',
                  title=f"GDP Trends in {continent}")
    msg = f"⏱ Data loaded in {elapsed:.2f} s (cached after first run)"
    return fig, msg

if __name__ == '__main__':
    app.run_server(debug=True)
