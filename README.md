# Anúncios de veículos

Projeto do Sprint 4 de Ferramentas de Desenvolvimento de Software da TripleTen.
O aplicativo permite explorar os anúncios de veículos nos Estados Unidos por
tipo de veículo, visualizar a distribuição da quilometragem e comparar preço
com quilometragem em um gráfico de dispersão.

## Funcionalidades

- Filtro por tipo de veículo.
- Indicadores de quantidade de anúncios, preço mediano e quilometragem mediana.
- Histograma interativo de quilometragem.
- Gráfico de dispersão de preço e quilometragem.
- Consulta dos dados selecionados.

O arquivo original tem 51.525 anúncios. A quilometragem está em milhas e os
preços estão em dólares americanos. Os gráficos excluem registros sem
quilometragem. Nenhum valor ausente é substituído e os valores extremos são
preservados. O notebook `notebooks/EDA.ipynb` documenta a análise inicial.

## Executar localmente

```bash
python -m venv .venv
# Linux/macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

O aplicativo abre na porta 10000 definida em `.streamlit/config.toml`.
Para executar o notebook, instale também `jupyter` e escolha o ambiente do projeto.

## Publicação no Render

Crie um Web Service Python vinculado ao repositório, usando uma instância gratuita.

- Build Command `pip install -r requirements.txt`
- Start Command `streamlit run app.py --server.address 0.0.0.0 --server.port $PORT`

O link público deve ser adicionado aqui após a conclusão e verificação do deploy.
Status atual da publicação: pendente de autenticação no Render.

## Dados

Conjunto de dados fornecido pela TripleTen, salvo como `vehicles_us.csv`.

Fonte https://practicum-content.s3.us-west-1.amazonaws.com/new-markets/Data_NEW_4_sprint/vehicles.csv
