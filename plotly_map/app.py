import dash
from dash import dcc, html, dash_table
from dash.dependencies import Input, Output
import plotly.express as px
import producer

app = dash.Dash(__name__)
app.title = "Live Dashboard with Pie Chart"

app.layout = html.Div([
    html.H1("📊 Live Dashboard", style={"textAlign": "center"}),

    html.Div([
        dcc.Graph(id="bar-chart", style={"width": "48%", "display": "inline-block"}),
        dcc.Graph(id="line-chart", style={"width": "48%", "display": "inline-block"})
    ]),

    html.Div([
        dcc.Graph(id="pie-chart", style={"width": "48%", "display": "inline-block"}),
    ]),

    html.H3("📋 Latest 5 Records"),
    dash_table.DataTable(
        id="live-table",
        columns=[
            {"name": "City", "id": "city"},
            {"name": "Country", "id": "country"},
            {"name": "X", "id": "x"},
            {"name": "Y", "id": "y"},
            {"name": "Value", "id": "value"},
            {"name": "Timestamp", "id": "timestamp"}
        ],
        style_table={"overflowX": "auto"},
        style_cell={"textAlign": "left", "padding": "5px"},
        page_size=5
    ),

    dcc.Interval(
        id="interval-component",
        interval=5000,  # 5 seconds
        n_intervals=0
    )
])

@app.callback(
    [Output("bar-chart", "figure"),
     Output("line-chart", "figure"),
     Output("pie-chart", "figure"),
     Output("live-table", "data")],
    [Input("interval-component", "n_intervals")]
)
def update_dashboard(n):
    producer.produce_data()
    df = producer.get_data()

    # Bar chart: last 10 cities
    bar_fig = px.bar(df.tail(10), x="city", y="value", color="country",
                     title="Bar Chart (Last 10 Cities)")

    # Line chart: last 20 unique cities
    if not df.empty:
        last_20_countries = df["country"].drop_duplicates().tail(20)
        df_cities = df[df["country"].isin(last_20_countries)]
    else:
        df_cities = df

    line_fig = px.line(df_cities, x="timestamp", y="value", color="country",
                       title="Line Chart (Value over Time for Last 20 Cities)")

    # Pie chart: sum of value per country (top 15 countries by value)
    if not df.empty:
        df_pie = df.groupby("country")["value"].sum().reset_index()
        df_pie = df_pie.sort_values("value", ascending=False).head(15)
        pie_fig = px.pie(df_pie, names="country", values="value",
                         title="Pie Chart: Total Value by Top 15 Countries")
    else:
        pie_fig = px.pie(title="Pie Chart: Total Value by Top 15 Countries")

    # Latest 5 records
    latest_records = df.tail(5).to_dict("records")

    return bar_fig, line_fig, pie_fig, latest_records

if __name__ == "__main__":
    app.run(debug=True, port=8050)
