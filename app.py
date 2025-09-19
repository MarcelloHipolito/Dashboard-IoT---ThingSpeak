import requests
import pandas as pd
import streamlit as st
import plotly.express as px

# ==========================
# CONFIGURAÇÕES INICIAIS
# ==========================
CHANNEL_ID = "2943258"
READ_API_KEY = "G3BDQS6I5PRGFEWR"
URL = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json?api_key={READ_API_KEY}&results=50"

st.set_page_config(page_title="Dashboard IoT - ThingSpeak", layout="wide")
st.title("🌡️💧 Dashboard IoT - ThingSpeak")
st.markdown("Monitoramento em **tempo real** de **umidade** e **temperatura**.")

# ==========================
# FUNÇÃO PARA PEGAR OS DADOS
# ==========================
def get_data():
    response = requests.get(URL)
    if response.status_code == 200:
        data = response.json()
        feeds = data["feeds"]
        df = pd.DataFrame(feeds)
        df["created_at"] = pd.to_datetime(df["created_at"])
        df["temperature"] = pd.to_numeric(df["field2"], errors="coerce")
        df["humidity"] = pd.to_numeric(df["field1"], errors="coerce")
        return df
    else:
        st.error("❌ Erro ao acessar a API do ThingSpeak")
        return pd.DataFrame()

# ==========================
# CARREGAR OS DADOS
# ==========================
df = get_data()

if not df.empty:
    # Pegar valores mais recentes
    latest_temp = df["temperature"].dropna().iloc[-1]
    latest_hum = df["humidity"].dropna().iloc[-1]

    # KPIs
    col1, col2 = st.columns(2)
    with col1:
        st.metric("🌡️ Temperatura Atual", f"{latest_temp:.1f} °C")
    with col2:
        st.metric("💧 Umidade Atual", f"{latest_hum:.1f} %")

    st.markdown("---")

    # ==========================
    # GRÁFICO DE TEMPERATURA
    # ==========================
    fig_temp = px.line(
        df,
        x="created_at",
        y="temperature",
        markers=True,
        title="📈 Variação da Temperatura",
        labels={"created_at": "Tempo", "temperature": "Temperatura (°C)"}
    )
    st.plotly_chart(fig_temp, use_container_width=True)

    # ==========================
    # GRÁFICO DE UMIDADE
    # ==========================
    fig_hum = px.line(
        df,
        x="created_at",
        y="humidity",
        markers=True,
        title="💧 Variação da Umidade",
        labels={"created_at": "Tempo", "humidity": "Umidade (%)"},
        color_discrete_sequence=["blue"]
    )
    st.plotly_chart(fig_hum, use_container_width=True)

    # ==========================
    # TABELA DOS ÚLTIMOS DADOS
    # ==========================
    st.subheader("📊 Últimos Registros")
    st.dataframe(df[["created_at", "temperature", "humidity"]].tail(10))

else:
    st.warning("⚠️ Nenhum dado disponível no momento.")
