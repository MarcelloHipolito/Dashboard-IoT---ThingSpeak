# 🌡️💧 Dashboard IoT com ThingSpeak e Streamlit

Este projeto implementa um **Dashboard interativo** em Python para monitorar dados de **umidade** e **temperatura** coletados de sensores via **ThingSpeak API**.  

O dashboard exibe gráficos interativos, métricas em tempo real e os últimos registros de dados.

---

## 🚀 Tecnologias utilizadas

- [Python](https://www.python.org/)  
- [Streamlit](https://streamlit.io/) → para o dashboard interativo  
- [Requests](https://docs.python-requests.org/) → para consumir a API HTTP  
- [Pandas](https://pandas.pydata.org/) → para manipulação dos dados  
- [Plotly](https://plotly.com/python/) → para gráficos interativos  

---

## 📡 Fonte dos dados (ThingSpeak)

- **Canal:** `2943258`  
- **Token de leitura:** `G3BDQS6I5PRGFEWR`  
- **Campos disponíveis:**
  - `field1`: Umidade  
  - `field2`: Temperatura  

---

## 📂 Estrutura do projeto

```
meu_projeto/
│── venv/              # ambiente virtual (opcional)
│── app.py             # código principal do dashboard
│── README.md          # documentação do projeto
```

---

## ⚙️ Como rodar o projeto

### 1️⃣ Clonar o repositório
```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

### 2️⃣ Criar e ativar ambiente virtual (opcional, mas recomendado)

- **Windows (PowerShell):**
```bash
python -m venv venv
.env\Scriptsctivate
```

- **Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Instalar dependências
```bash
pip install -r requirements.txt
```

> Caso não tenha o `requirements.txt`, instale manualmente:
```bash
pip install streamlit requests pandas plotly
```

### 4️⃣ Rodar o dashboard
```bash
streamlit run app.py
```

O Streamlit abrirá automaticamente no navegador em:  
👉 `http://localhost:8501`

---

## 📊 Funcionalidades

✅ Leitura dos dados em tempo real da API do ThingSpeak  
✅ Exibição de **métricas atuais** (umidade e temperatura)  
✅ Gráficos interativos de **umidade** e **temperatura**  
✅ Tabela com os **últimos registros**  

---

## 📸 Exemplo de uso

- **Dashboard inicial com KPIs:**  
Mostra os últimos valores de temperatura e umidade.  

- **Gráficos interativos:**  
Permite dar zoom, passar o mouse e ver os valores.  

- **Tabela de dados:**  
Mostra os últimos 10 registros coletados.  

---

## 👨‍💻 Autor
Marcello Henrique

Projeto desenvolvido como parte da disciplina **Arquitetura e Protocolos IoT**.  
Criado com ❤️ em Python + Streamlit.
