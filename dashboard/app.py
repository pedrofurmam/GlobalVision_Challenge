import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# --- CONFIGURAÇÃO DA PÁGINA ---
st.set_page_config(layout="wide", page_title="GlobalVision Dashboard")

# --- LOGO E TÍTULO CENTRALIZADOS ---
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.image("globalvisionlogo.png", use_container_width=True)
    st.markdown("<h1 style='text-align: center;'> Support Analysis Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'><strong>Candidate:</strong> Pedro Furmam | <strong>Challenge:</strong> GlobalVision Support Case Analysis</p>", unsafe_allow_html=True)
st.markdown("---")

# --- CARREGAMENTO DE DADOS (Baseado em CSV) ---
@st.cache_data
def load_data():
    csv_path = r'c:\Users\pedro\OneDrive\Documentos\Projetos2026\GlobalVision_Challenge\dashboard\final_support_cases_dataset.csv'
    df = pd.read_csv(csv_path)
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("Error: The file 'final_support_cases_dataset.csv' was not found. Please run the last cell of your notebook first!")
    st.stop()

# --- BARRA LATERAL (FILTROS) ---
st.sidebar.header("🎛️ Interactive Filters")

# Filtro de Período
periods = df['created_period'].unique()
periods_sorted = sorted(periods)
selected_periods = st.sidebar.multiselect("Select Periods", options=periods_sorted, default=periods_sorted)

# Aplicar Filtro
if selected_periods:
    df_filtered = df[df['created_period'].isin(selected_periods)]
else:
    df_filtered = df

st.sidebar.markdown("---")
st.sidebar.info("💡 **Tip:** Use filters to select a specific period for analysis.")

# --- KPIs (MÉTRICAS PRINCIPAIS) ---
# Usando as mesmas proporções do logo para alinhamento perfeito
kpi_left, kpi_center, kpi_right = st.columns([1, 2, 0.5])
with kpi_center:
    kpi1, kpi2, kpi3 = st.columns(3)
    
    # Métrica 1: Volume Total
    kpi1.metric("Total Cases", len(df_filtered))
    
    # Métrica 2: Backlog
    
    open_cases_count = len(df_filtered[df_filtered['time_to_resolution'] == 'Still Open'])
    kpi2.metric("Open Cases (Backlog)", open_cases_count)
    
    # Métrica 3: Risco de 
    
    risk_count = len(df_filtered[df_filtered['sla_risk_flag'] == 1])
    kpi3.metric("Time Resolution Risk Cases", risk_count, delta_color="inverse")

st.divider()

# --- SEÇÃO DE GRÁFICOS ---


# Linha 1: Tendência e Categoria (um embaixo do outro)
st.subheader("📈 Monthly Case Trend")
# Agrupando dados
vol_monthly = df_filtered.groupby('created_period')['case_number'].count()

# Plotando
fig1, ax1 = plt.subplots(figsize=(8, 3))
sns.lineplot(x=vol_monthly.index, y=vol_monthly.values, marker='o', color='#2c3e50', ax=ax1)

# Formatando
plt.xticks(rotation=45)
ax1.set_xlabel("Month")
ax1.set_ylabel("Number of Cases")
ax1.grid(axis='y', linestyle='--', alpha=0.5)
st.pyplot(fig1)

# Gráfico 2: Distribuição dos casos por tempo de resolução
st.subheader("⏱️ Case Distribution by Resolution Time")
resolution_order = ['Immediate', 'Fast', 'Medium', 'Slow', 'Still Open']
fig2, ax2 = plt.subplots(figsize=(8, 4))
sns.countplot(data=df_filtered, x='time_to_resolution', order=resolution_order, palette='viridis', ax=ax2)
total = len(df_filtered)
for p in ax2.patches:
    height = p.get_height()
    perc = '{:.1f}%'.format(100 * height / total)
    ax2.annotate(f'{height}\n({perc})', (p.get_x() + p.get_width() / 2., height),
                ha='center', va='bottom', fontsize=10, color='black', xytext=(0, 5),
                textcoords='offset points')
ax2.set_xlabel('Resolution Time Category')
ax2.set_ylabel('Number of Cases')
plt.xticks(rotation=45)
ax2.set_ylim(0, total * 0.6)
sns.despine(left=True)
plt.tight_layout()
st.pyplot(fig2)

# Gráfico 3: Top 10 tipos de casos
st.subheader("🏷️ Top 10 Case Types")
top_10_case_types = df_filtered['case_type'].value_counts().nlargest(10).index
fig3, ax3 = plt.subplots(figsize=(10, 5))
sns.countplot(data=df_filtered[df_filtered['case_type'].isin(top_10_case_types)], y='case_type', order=top_10_case_types, palette='Set2', ax=ax3)
for p in ax3.patches:
    width = p.get_width()
    perc = '{:.1f}%'.format(100 * width / total)
    ax3.annotate(f'{width}\n({perc})', (width, p.get_y() + p.get_height() / 2.),
                ha='left', va='center', fontsize=10, color='black', xytext=(5, 0),
                textcoords='offset points')
ax3.set_xlabel('Number of Cases')
ax3.set_ylabel('Case Type')
sns.despine(bottom=True, right=True)
plt.tight_layout()
st.pyplot(fig3)

# Gráfico 4: Distribuição dos casos de risco de SLA por prioridade
st.subheader("⚠️ Time Risk Cases Distribution by Priority")
df_sla_risk = df_filtered[df_filtered['sla_risk_flag'] == 1].copy()
df_sla_risk['case_priority'] = df_sla_risk['case_priority'].replace({'not_priority': 'Low'})
priority_order = ['Urgent', 'High', 'Normal', 'Low']
fig4, ax4 = plt.subplots(figsize=(8, 4))
sns.countplot(data=df_sla_risk, x='case_priority', order=priority_order, palette='Reds', ax=ax4)
for p in ax4.patches:
    height = p.get_height()
    ax4.annotate(f'{height}', (p.get_x() + p.get_width() / 2., height),
                ha='center', va='bottom', fontsize=10, color='black', xytext=(0, 5),
                textcoords='offset points')
ax4.set_xlabel('Case Priority')
ax4.set_ylabel('Number of SLA Risk Cases')
sns.despine(left=True)
plt.tight_layout()
st.pyplot(fig4)

# Gráfico 5: Top 10 produtos
st.subheader("📦 Top 10 Case Products")
top_10_case_products = df_filtered['case_product'].value_counts().nlargest(10).index
fig5, ax5 = plt.subplots(figsize=(10, 5))
sns.countplot(data=df_filtered[df_filtered['case_product'].isin(top_10_case_products)], x='case_product', order=top_10_case_products, palette='Set3', ax=ax5)
for p in ax5.patches:
    height = p.get_height()
    ax5.annotate(f'{height}', (p.get_x() + p.get_width() / 2., height),
                ha='center', va='bottom', fontsize=10, color='black', xytext=(0, 5),
                textcoords='offset points')
ax5.set_xlabel('Case Product')
ax5.set_ylabel('Number of Cases')
plt.xticks(rotation=45)
sns.despine(left=True)
plt.tight_layout()
st.pyplot(fig5)

# Gráfico 6: Heatmap de produto vs tipo de caso
st.subheader("🔥 Heatmap: Product vs Case Type")
top_5_products = df_filtered['case_product'].value_counts().nlargest(5).index
top_5_case_types = df_filtered['case_type'].value_counts().nlargest(5).index
cross_tab = pd.crosstab(
    df_filtered[df_filtered['case_product'].isin(top_5_products) & df_filtered['case_type'].isin(top_5_case_types)]['case_product'],
    df_filtered['case_type']
)
fig6, ax6 = plt.subplots(figsize=(12, 6))
sns.heatmap(cross_tab, annot=True, fmt='d', cmap='YlGnBu', cbar_kws={'label': 'Number of Cases'}, ax=ax6)
ax6.set_ylabel('Case Product')
ax6.set_xlabel('Case Type')
plt.tight_layout()
st.pyplot(fig6)

# Gráfico 7: Top 10 contas com mais casos
st.subheader("🏢 Top 10 Accounts with Most Cases")
top_10_accounts = df_filtered['account_name'].value_counts().nlargest(10).index
fig7, ax7 = plt.subplots(figsize=(10, 5))
sns.countplot(data=df_filtered[df_filtered['account_name'].isin(top_10_accounts)], y='account_name', order=top_10_accounts, palette='Blues', ax=ax7)
for p in ax7.patches:
    width = p.get_width()
    perc = '{:.1f}%'.format(100 * width / total)
    ax7.annotate(f'{width}\n({perc})', (width, p.get_y() + p.get_height() / 2.),
                ha='left', va='center', fontsize=10, color='black', xytext=(5, 0),
                textcoords='offset points')
ax7.set_xlabel('Number of Cases')
ax7.set_ylabel('Account Name')
sns.despine(bottom=True, right=True)
plt.tight_layout()
st.pyplot(fig7)

# --- RODAPÉ / INSIGHTS ---
st.divider()
st.header("📊 Key Insights & Recommendations")

col_insight1, col_insight2 = st.columns(2)

with col_insight1:
    st.subheader("🔍 Main Findings")
    st.markdown("""
    **Operational Issue (The "Licensing" Issue):**
    -Approximately **30% of total support volume** is driven solely by *"License Activation"*, specifically for the **GVD** product (1,166 cases). 

    **Critical Time Risk (The "Red Flag"):**
    -There is a severe failure in priority management. Currently, **35 "Urgent" cases have breached their SLA** (overdue), alongside a backlog of 1,186 "Normal" cases. 

    **Data Quality Blind Spot ("Undefined"):**
    -Governance is lacking: **35% of all cases** are classified as *"Undefined"* or *"Other"*.
    """)

with col_insight2:
    st.subheader("💼 Actionable Recommendations")
    st.markdown("""
    **1. Implement Automation for High-Volume Issues:**
    - Create self-service portal for License Activation (GVD product)
    - Develop automated workflows for common 'Immediate' resolution cases
    
    **2.Optimize Case Lifecycle Management:**
    - Create a "Fast Lane": Assign dedicated engineers to resolve Urgent cases immediately, ensuring no VIP client waits in the general queue.
    - Clean the Backlog: Use automation to close inactive tickets after 10 days.
                
    """)

