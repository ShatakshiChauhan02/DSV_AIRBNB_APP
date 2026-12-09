
from dash import Dash, html

app=Dash(__name__)

app.layout = html.Div([
    html.H1("Welcome to Python Dash"),
    html.P("My First Interactive Dashboard"),
    html.H2("Learning Dash Framework")
])

if __name__ == "__main__":
    app.run(debug=True)