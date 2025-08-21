# covid19_tracker.py
"""
🌍 COVID-19 Global Data Tracker
Autor: Engenheiro Vortex (Ebenezer C. Vilola Cangondo)

Descrição:
Este script coleta dados da COVID-19, processa informações
e gera visualizações simples sobre a pandemia global.
"""

import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# 1. Carregar dados
# -------------------------------
def carregar_dados():
    try:
        url = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
        print("📥 Baixando dados...")
        df = pd.read_csv(url)
        print("✅ Dados carregados com sucesso!")
        return df
    except Exception as e:
        print("❌ Erro ao carregar os dados:", e)
        return None

# -------------------------------
# 2. Resumo global
# -------------------------------
def resumo_global(df):
    print("\n🌍 Resumo Global da COVID-19")
    latest_date = df["date"].max()
    df_latest = df[df["date"] == latest_date]

    total_cases = df_latest["total_cases"].sum()
    total_deaths = df_latest["total_deaths"].sum()

    print(f"📅 Última atualização: {latest_date}")
    print(f"✅ Casos confirmados: {total_cases:,.0f}")
    print(f"💀 Mortes confirmadas: {total_deaths:,.0f}")

# -------------------------------
# 3. Top 10 países
# -------------------------------
def top10_paises(df):
    latest_date = df["date"].max()
    df_latest = df[df["date"] == latest_date]

    top10 = df_latest.groupby("location")["total_cases"].sum().nlargest(10)
    print("\n🏆 Top 10 países com mais casos:")
    print(top10)

    # Gráfico
    plt.figure(figsize=(10,6))
    top10.plot(kind="bar", color="royalblue")
    plt.title("Top 10 países com mais casos de COVID-19")
    plt.xlabel("País")
    plt.ylabel("Total de casos")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# -------------------------------
# 4. Evolução de um país específico
# -------------------------------
def evolucao_pais(df, pais):
    df_pais = df[df["location"] == pais]

    if df_pais.empty:
        print(f"⚠️ País '{pais}' não encontrado na base de dados.")
        return

    print(f"\n📊 Evolução da COVID-19 em {pais}")

    plt.figure(figsize=(12,6))
    plt.plot(df_pais["date"], df_pais["total_cases"], label="Casos confirmados", color="blue")
    plt.plot(df_pais["date"], df_pais["total_deaths"], label="Mortes confirmadas", color="red")

    plt.title(f"Evolução da COVID-19 em {pais}")
    plt.xlabel("Data")
    plt.ylabel("Número de casos")
    plt.legend()
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# -------------------------------
# 5. Função principal
# -------------------------------
def main():
    df = carregar_dados()
    if df is not None:
        resumo_global(df)
        top10_paises(df)

        # Perguntar ao usuário por um país específico
        pais = input("\nDigite o nome de um país para ver a evolução (ex: Angola, Brazil, Portugal): ")
        evolucao_pais(df, pais)

if __name__ == "__main__":
    main()
