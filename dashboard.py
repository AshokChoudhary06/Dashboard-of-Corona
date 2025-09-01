import pandas as pd 
import numpy as np
import dash
import plotly.express as px
from dash import dcc, html
from dash.dependencies import Input, Output 


external_stylesheets  = [
    {
        "href": "https://stackpath.bootstrapcdn.com/bootstrap/4.1.3/css/bootstrap.min.css",
        'rel' : 'stylesheet',
        'integrity': "sha384-MCw98/SFnGE8fJT3GXwEOngsV7Zt27NXFoaoApmYm81iuXoPkFOJwJ8ERdknLPMO",
        'crossorigin': "anonymous"
    }
] #adding bootstrap css

indi = pd.read_csv('IndividualDetails.csv')
total = indi.shape[0]
active = indi[indi['current_status']== 'Hospitalized'].shape[0]
rec  = indi[indi['current_status']== 'Recovered'].shape[0]
death = indi[indi['current_status']== 'Deceased'].shape[0]

covid = pd.read_csv('covid_19_india.csv')
covid['Date'] = pd.to_datetime(covid['Date'])
covid['month'] = covid['Date'].dt.month_name()
covid.sort_values('Date', inplace = True)

fig = px.line(covid , x = 'Date', y = 'Confirmed', color= 'State/UnionTerritory', title = 'Covid-19 Confirmed Cases Over Time', hover_data = 'Date')
fig.update_xaxes(dtick = 'M1', tickangle = -45)

option = [
    {'label': 'All', 'value':'All'},
    {'label':'Hospitalized', 'value':'Hospitalized'},
    {'label':'Recovered', 'value':'Recovered'},
    {'label':'Deceased', 'value':'Deceased'}
]


app = dash.Dash(__name__, external_stylesheets=external_stylesheets)
server = app.server

app.layout = html.Div([
    html.H1('CoronaVirus DashBoard', style = {'text-align':'center', 'color':"#78cafa"}),
    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.H3('Total Cases', className= 'text-light'),
                    html.H4(total, className = 'text-light')
                ], className = 'card-body')
            ], className = 'card bg-danger')
        ], className = 'col-md-3'),
        html.Div([
            html.Div([
                html.Div([
                    html.H3('Active Cases', className= 'text-light'),
                    html.H4(active, className = 'text-light')
                ], className = 'card-body')
            ], className = 'card bg-info')
        ], className = 'col-md-3'),
        html.Div([
            html.Div([
                html.Div([
                    html.H3('Recovered Cases', className= 'text-light'),
                    html.H4(rec, className = 'text-light')
                ], className = 'card-body')
            ], className = 'card bg-warning')
        ], className = 'col-md-3'),
        html.Div([
            html.Div([
                html.Div([
                    html.H3('Death', className= 'text-light'),
                    html.H4(death, className = 'text-light')
                ], className = 'card-body')
            ], className = 'card bg-success')
        ], className = 'col-md-3')
    ], className = 'row'),
    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    dcc.Graph(
                        figure = px.bar(covid, x  ='State/UnionTerritory', y = 'Deaths', title = 'Deaths per State in 2020',hover_data = 'month', labels= {'Deaths':'No. of Deaths'})
                    )
                ], className='card-body')
            ], className = 'card')
        ],className = 'col-md-12')
    ], className= 'row'),
    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    dcc.Graph(figure = fig)
                ], className = 'card-body')
            ] ,className = 'card')
        ], className = 'col-md-12')
    ],className = 'row'),
    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    dcc.Dropdown(id = 'picker', options=option, value= 'All'),
                    dcc.Graph(id = 'graph')
                ],className='card-body')
            ],className = 'card')
        ], className= 'col-md-12')
    ], className= 'row')
], className = 'container')


@app.callback(Output('graph', 'figure'), [Input('picker', 'value')])
def update_graph(type):
    if type == 'All':
        detect = indi.detected_state.value_counts().reset_index()
        return px.bar(detect, x= 'detected_state', y = 'count', labels={'detected_state':'State', 'count':'No. of Cases'})
    else:
        df = indi[indi['current_status']== type]
        detect = df.detected_state.value_counts().reset_index()
        return px.bar(detect, x= 'detected_state', y = 'count', labels={'detected_state':'State', 'count':'No. of Cases'})

if __name__ == '__main__':
    app.run(debug=True)