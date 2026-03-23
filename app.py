import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

df = pd.read_csv(r'C:\Users\rafae\Desktop\projeto-analise-ecommerce-app\data\ecommerce_estatistica.csv')

def cria_graficos(df):
    # Histograma
    fig1 = px.histogram(
        df,
        x='Preço',
        nbins=30,
        opacity=0.8,
        marginal='box',   # mostra boxplot em cima
    )

    fig1.update_layout(
        title='Distribuição dos Preços dos Produtos',
        xaxis_title='Preço (R$)',
        yaxis_title='Quantidade de Produtos',
        bargap=0.05
    )

    # Gráfico de Pizza
    top_marcas = (
        df['Marca']
        .value_counts()
        .nlargest(5)
        .reset_index()
    )

    top_marcas.columns = ['Marca', 'Quantidade']

    fig2 = px.pie(
        top_marcas,
        names='Marca',
        values='Quantidade',
    hole=0.4
    )

    fig2.update_layout(
        title='Top 5 Marcas com Mais Produtos'
    )

    # Gráfico de Bolha
    fig3 = px.scatter(
        df, 
        x='Preço', 
        y='Qtd_Vendidos_Cod', 
        size='N_Avaliações', 
        size_max=60
    )
    fig3.update_layout(
        title='Relação entre Preço, Quantidade Vendida e Avaliações',
        xaxis_title='Preço (R$)',
        yaxis_title='Quantidade Vendida'
    )

    # Gráfico de Linha
    df_linha = df.groupby(
        ['Temporada']
    )['Qtd_Vendidos_Cod'].mean().reset_index()

    fig4 = px.line(
        df_linha,
        x='Temporada',
        y='Qtd_Vendidos_Cod',
        markers=True
    )

    fig4.update_layout(
        title='Média de Quantidade Vendida por Temporada',
        xaxis_title='Temporada',
        yaxis_title='Quantidade Vendida'
    )
    
    # Gráfico #3D
    fig5 = px.scatter_3d(
        df, 
        x='Preço', 
        y='Qtd_Vendidos_Cod', 
        z='N_Avaliações', 
    )

    fig5.update_layout(
        title='Relação entre Preço, Quantidade Vendida e Avaliações',
        scene=dict(
        xaxis_title='Preço (R$)',
        yaxis_title='Quantidade Vendida',
        zaxis_title='Número de Avaliações'
    ))

    # Gráfico de Barra
    df_barra = df.groupby(
        'Marca'
    )['Qtd_Vendidos_Cod'].sum().reset_index()

    df_barra = df_barra.sort_values(
        by='Qtd_Vendidos_Cod',
        ascending=False
    ).head(10)

    fig6 = px.bar(
        df_barra,
        x='Marca',
        y='Qtd_Vendidos_Cod',
        color='Marca'
    )

    fig6.update_layout(
        title='Top 10 Marcas com Maior Volume de Vendas',
        xaxis_title='Marca',
        yaxis_title='Quantidade Vendida',
        showlegend=False
    )
    return fig1, fig2, fig3, fig4, fig5, fig6

def cria_app(df):
    # Cria App
    app = Dash(__name__)

    fig1, fig2, fig3, fig4, fig5, fig6 = cria_graficos(df)

    app.layout = html.Div([
        dcc.Graph(figure=fig1),
        dcc.Graph(figure=fig2),
        dcc.Graph(figure=fig3),
        dcc.Graph(figure=fig4),
        dcc.Graph(figure=fig5),
        dcc.Graph(figure=fig6)
    ])
    return app

# Executa o app
if __name__ == '__main__':
    app = cria_app(df)
    app.run(debug=True)