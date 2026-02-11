import streamlit as st
from google import genai
from google.genai import types
import pandas as pd
import json
from datetime import datetime

# Language dictionaries
LANGUAGES = {
    'en': {
        'page_title': 'TORO RANK - AI Query Expansion Tool',
        'main_header': 'AI Query Expansion Tool',
        'main_subtitle': 'Professional SEO Analysis & AI Search Optimization',
        'config_header': 'Configuration',
        'api_key_label': 'Gemini API Key',
        'api_key_help': 'Get your free key at ai.google.dev',
        'model_label': 'AI Model',
        'model_help': 'gemini-2.5-flash recommended',
        'query_label': 'Enter Your Query',
        'query_placeholder': 'What are the best SEO tools for 2026',
        'mode_label': 'Analysis Depth',
        'mode_simple': 'Simple (10-15 queries)',
        'mode_complex': 'Deep (20-30 queries)',
        'mode_help': 'Simple = focused, Deep = comprehensive',
        'examples_header': '💡 Example Queries',
        'example_1': 'Best WordPress hosting 2026',
        'example_2': 'How to rank in AI Overview',
        'example_3': 'Local SEO strategies Bulgaria',
        'list_models_btn': 'Show Available Models',
        'info_header': 'Usage Info',
        'info_tokens': '~2,000-4,000 tokens/request',
        'info_cost': '≈ $0.001-0.002 per analysis',
        'info_limit': 'Free: 1,500 requests/day',
        'analyze_btn': 'Analyze Query',
        'enter_query_warning': 'Please enter a query for analysis',
        'analyzing': 'Analyzing with {model}...',
        'generated_success': 'Generated {count} queries',
        'truncated_warning': 'Response was truncated and auto-fixed. Try again or use a simpler query.',
        'target_count': 'Target',
        'generated_count': 'Generated',
        'match_rate': 'Match',
        'ai_analysis': 'AI Analysis',
        'query_distribution': 'Query Type Distribution',
        'type_header': 'Type',
        'count_header': 'Count',
        'all_queries': 'All Generated Queries',
        'query_column': 'Query',
        'type_column': 'Type',
        'intent_column': 'Intent',
        'reasoning_column': 'Reasoning',
        'download_csv': 'Download CSV',
        'download_json': 'Download JSON',
        'history_header': 'Recent Queries',
        'no_history': 'No query history yet',
        'clear_history': 'Clear History',
        'footer_tools': 'Professional SEO Tools & Consulting',
        'footer_privacy': 'API keys never stored • Built with Streamlit & Google Gemini',
    },
    'bg': {
        'page_title': 'TORO RANK - AI Query Expansion Инструмент',
        'main_header': 'AI Query Expansion Инструмент',
        'main_subtitle': 'Професионален SEO анализ и AI search оптимизация',
        'config_header': 'Конфигурация',
        'api_key_label': 'Gemini API Ключ',
        'api_key_help': 'Вземи безплатен ключ от ai.google.dev',
        'model_label': 'AI Модел',
        'model_help': 'gemini-2.5-flash е препоръчителен',
        'query_label': 'Въведи заявка',
        'query_placeholder': 'Какви са най-добрите SEO инструменти за 2026',
        'mode_label': 'Дълбочина на анализ',
        'mode_simple': 'Опростен (10-15 заявки)',
        'mode_complex': 'Задълбочен (20-30 заявки)',
        'mode_help': 'Опростен = фокусиран, Задълбочен = всеобхватен',
        'examples_header': '💡 Примерни заявки',
        'example_1': 'Най-добър WordPress хостинг 2026',
        'example_2': 'Как да се класирам в AI Overview',
        'example_3': 'Локално SEO стратегии България',
        'list_models_btn': 'Покажи налични модели',
        'info_header': 'Информация',
        'info_tokens': '~2,000-4,000 tokens/заявка',
        'info_cost': '≈ $0.001-0.002 на анализ',
        'info_limit': 'Безплатно: 1,500 заявки/ден',
        'analyze_btn': 'Анализирай заявката',
        'enter_query_warning': 'Моля въведи заявка за анализ',
        'analyzing': 'Анализирам с {model}...',
        'generated_success': 'Генерирани {count} заявки',
        'truncated_warning': 'Отговорът беше прекъснат и автоматично поправен. Опитай пак или използвай по-проста заявка.',
        'target_count': 'Целеви',
        'generated_count': 'Генерирани',
        'match_rate': 'Успех',
        'ai_analysis': 'AI Анализ',
        'query_distribution': 'Разпределение по типове',
        'type_header': 'Тип',
        'count_header': 'Брой',
        'all_queries': 'Всички генерирани заявки',
        'query_column': 'Заявка',
        'type_column': 'Тип',
        'intent_column': 'Интент',
        'reasoning_column': 'Обяснение',
        'download_csv': 'Изтегли CSV',
        'download_json': 'Изтегли JSON',
        'history_header': 'Последни заявки',
        'no_history': 'Все още няма история',
        'clear_history': 'Изчисти историята',
        'footer_tools': 'Професионални SEO инструменти и консултации',
        'footer_privacy': 'API ключът не се записва • Построено с Streamlit & Google Gemini',
    }
}

# Initialize session state
if 'language' not in st.session_state:
    st.session_state.language = 'en'
if 'query_history' not in st.session_state:
    st.session_state.query_history = []

def t(key):
    """Translation helper"""
    return LANGUAGES[st.session_state.language].get(key, key)

# Page config
st.set_page_config(
    page_title=t('page_title'),
    page_icon="https://tororank.com/wp-content/uploads/2026/02/cropped-cropped-toro-rank-logo-3.webp",
    layout="wide",
    initial_sidebar_state="expanded"
)

# TORO RANK Custom CSS - Matching website colors exactly
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Main container background */
    .main {
        background: linear-gradient(135deg, #0a1628 0%, #0d1d35 100%);
        color: #ffffff;
    }
    
    /* Sidebar - TORO RANK Dark Blue Theme */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0a1628 0%, #0d1d35 100%) !important;
        border-right: 1px solid rgba(0, 196, 212, 0.2);
    }
    
    [data-testid="stSidebar"] * {
        color: #ffffff !important;
    }
    
    [data-testid="stSidebar"] label {
        color: #a0aec0 !important;
        font-weight: 500 !important;
        font-size: 0.875rem !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] textarea,
    [data-testid="stSidebar"] select {
        background-color: rgba(255, 255, 255, 0.05) !important;
        color: #ffffff !important;
        border: 1px solid rgba(0, 196, 212, 0.3) !important;
        border-radius: 8px !important;
        transition: all 0.3s ease;
    }
    
    [data-testid="stSidebar"] input:focus,
    [data-testid="stSidebar"] textarea:focus {
        border-color: #00C4D4 !important;
        box-shadow: 0 0 0 3px rgba(0, 196, 212, 0.1) !important;
    }
    
    /* Main header styling - TORO RANK style */
    .main-header {
        background: linear-gradient(135deg, #0a1628 0%, #00C4D4 100%);
        padding: 3rem 2rem;
        border-radius: 16px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(0, 196, 212, 0.2);
        border: 1px solid rgba(0, 196, 212, 0.3);
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: radial-gradient(circle at top right, rgba(0, 196, 212, 0.1) 0%, transparent 70%);
        pointer-events: none;
    }
    
    .main-header h1 {
        color: #ffffff !important;
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        margin: 0 !important;
        position: relative;
        z-index: 1;
    }
    
    .main-header p {
        color: #a0d9e0 !important;
        font-size: 1.1rem !important;
        margin-top: 0.5rem !important;
        position: relative;
        z-index: 1;
    }
    
    /* Language toggle */
    .language-toggle {
        display: flex;
        gap: 0.5rem;
        margin-bottom: 1.5rem;
        padding: 0.3rem;
        background: rgba(0, 196, 212, 0.1);
        border-radius: 10px;
        border: 1px solid rgba(0, 196, 212, 0.2);
    }
    
    /* Buttons - TORO RANK Cyan */
    .stButton>button {
        background: linear-gradient(135deg, #00C4D4 0%, #0097a7 100%) !important;
        color: #0a1628 !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.75rem 2rem !important;
        font-weight: 600 !important;
        font-size: 1rem !important;
        transition: all 0.3s ease !important;
        width: 100%;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        box-shadow: 0 4px 15px rgba(0, 196, 212, 0.3);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(0, 196, 212, 0.5) !important;
        background: linear-gradient(135deg, #0097a7 0%, #00C4D4 100%) !important;
    }
    
    /* Metrics - Cyan accents */
    [data-testid="stMetricValue"] {
        font-size: 2.5rem !important;
        font-weight: 700 !important;
        color: #00C4D4 !important;
    }
    
    [data-testid="stMetricLabel"] {
        color: #a0aec0 !important;
        font-size: 0.875rem !important;
        text-transform: uppercase;
        letter-spacing: 0.05em;
    }
    
    /* Download buttons */
    .stDownloadButton>button {
        background: rgba(0, 196, 212, 0.1) !important;
        color: #00C4D4 !important;
        border: 1px solid rgba(0, 196, 212, 0.3) !important;
    }
    
    .stDownloadButton>button:hover {
        background: rgba(0, 196, 212, 0.2) !important;
        border-color: #00C4D4 !important;
    }
    
    /* Info/Success/Warning boxes */
    .stAlert {
        background: rgba(0, 196, 212, 0.05) !important;
        border-left: 4px solid #00C4D4 !important;
        color: #ffffff !important;
        border-radius: 8px;
    }
    
    /* DataFrames */
    [data-testid="stDataFrame"] {
        border: 1px solid rgba(0, 196, 212, 0.2);
        border-radius: 10px;
        overflow: hidden;
    }
    
    /* Code blocks */
    code {
        background: rgba(0, 196, 212, 0.1) !important;
        color: #00C4D4 !important;
        padding: 0.2rem 0.4rem;
        border-radius: 4px;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        background: rgba(0, 196, 212, 0.05);
        border-radius: 8px;
        color: #ffffff !important;
    }
    
    /* Footer */
    .toro-footer {
        text-align: center;
        padding: 3rem 2rem;
        margin-top: 4rem;
        border-top: 1px solid rgba(0, 196, 212, 0.2);
        color: #a0aec0;
    }
    
    .toro-footer a {
        color: #00C4D4;
        text-decoration: none;
        font-weight: 600;
        transition: color 0.3s;
    }
    
    .toro-footer a:hover {
        color: #00e5ff;
        text-decoration: underline;
    }
    
    /* Logo container */
    .logo-container {
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 1rem 0;
        margin-bottom: 1.5rem;
    }
    
    .logo-container img {
        max-width: 200px;
        height: auto;
    }
    
    /* Example queries */
    .example-query {
        background: rgba(0, 196, 212, 0.05);
        padding: 0.5rem 1rem;
        border-radius: 8px;
        border-left: 3px solid #00C4D4;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.3s;
        font-size: 0.9rem;
    }
    
    .example-query:hover {
        background: rgba(0, 196, 212, 0.1);
        transform: translateX(5px);
    }
    
    /* History items */
    .history-item {
        background: rgba(0, 196, 212, 0.05);
        padding: 0.5rem 1rem;
        border-radius: 6px;
        margin: 0.3rem 0;
        font-size: 0.85rem;
        color: #a0d9e0;
    }
    
    /* Divider */
    hr {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, rgba(0, 196, 212, 0.3), transparent);
        margin: 1.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
# Logo
st.sidebar.markdown("""
<div class="logo-container">
    <img src="https://tororank.com/wp-content/uploads/2026/02/cropped-cropped-toro-rank-logo-3.webp" alt="TORO RANK">
</div>
""", unsafe_allow_html=True)

# Language toggle
st.sidebar.markdown(f"<div style='text-align: center; margin-bottom: 1rem;'><strong style='color: #00C4D4;'>🌐 Language</strong></div>", unsafe_allow_html=True)
col1, col2 = st.sidebar.columns(2)
with col1:
    if st.button("🇬🇧 EN", use_container_width=True, type="primary" if st.session_state.language == 'en' else "secondary"):
        st.session_state.language = 'en'
        st.rerun()
with col2:
    if st.button("🇧🇬 BG", use_container_width=True, type="primary" if st.session_state.language == 'bg' else "secondary"):
        st.session_state.language = 'bg'
        st.rerun()

st.sidebar.markdown("---")

# Header
st.markdown(f"""
<div class="main-header">
    <h1>{t('main_header')}</h1>
    <p>{t('main_subtitle')}</p>
</div>
""", unsafe_allow_html=True)

# Sidebar config
st.sidebar.markdown(f"### {t('config_header')}")

gemini_key = st.sidebar.text_input(t('api_key_label'), type="password", help=t('api_key_help'))

model_name = st.sidebar.selectbox(
    t('model_label'),
    [
        "models/gemini-2.5-flash",
        "models/gemini-2.0-flash",
        "models/gemini-2.5-pro",
    ],
    index=0,
    help=t('model_help')
)

query_placeholder = t('query_placeholder')
user_query = st.sidebar.text_area(t('query_label'), query_placeholder, height=100)

mode = st.sidebar.radio(
    t('mode_label'),
    [t('mode_simple'), t('mode_complex')],
    help=t('mode_help')
)

# Example queries
st.sidebar.markdown(f"### {t('examples_header')}")
examples = [t('example_1'), t('example_2'), t('example_3')]
for ex in examples:
    if st.sidebar.button(f"💡 {ex}", key=f"ex_{ex}", use_container_width=True):
        user_query = ex
        st.rerun()

st.sidebar.markdown("---")

# Info
st.sidebar.markdown(f"**{t('info_header')}**")
st.sidebar.caption(t('info_tokens'))
st.sidebar.caption(t('info_cost'))
st.sidebar.caption(t('info_limit'))

# Query history
if st.session_state.query_history:
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"### {t('history_header')}")
    for i, hist in enumerate(reversed(st.session_state.query_history[-5:])):
        st.sidebar.markdown(f"<div class='history-item'>{hist['query'][:40]}...</div>", unsafe_allow_html=True)
    if st.sidebar.button(t('clear_history'), use_container_width=True):
        st.session_state.query_history = []
        st.rerun()

if not gemini_key:
    st.info(f"👈 {t('api_key_help')}")
    st.stop()

# Initialize client
try:
    client = genai.Client(api_key=gemini_key)
except Exception as e:
    st.error(f"❌ {e}")
    st.stop()

# Generate function (same as before)
def create_prompt(query, is_complex):
    min_count = 20 if is_complex else 10
    depth = "comprehensive" if is_complex else "focused"
    return f"""Simulate AI search query expansion for: "{query}"

Generate {min_count}+ queries. Include: reformulations, related queries, implicit questions, comparisons, entity expansions.

Output ONLY JSON:
{{
  "count": <number>,
  "reasoning": "<why this count>",
  "queries": [
    {{"q": "<query>", "type": "<type>", "intent": "<intent>", "why": "<reason>"}}
  ]
}}"""

def generate_queries(query, is_complex, model):
    prompt = create_prompt(query, is_complex)
    try:
        response = client.models.generate_content(
            model=model,
            contents=prompt,
            config=types.GenerateContentConfig(temperature=0.7, max_output_tokens=4096)
        )
        
        text = response.text.strip()
        if text.startswith("```json"):
            text = text[7:]
        if text.endswith("```"):
            text = text[:-3]
        text = text.strip()
        
        # Fix incomplete JSON
        if text.count('{') > text.count('}') or text.count('[') > text.count(']'):
            last_complete = text.rfind('},')
            if last_complete > 0:
                text = text[:last_complete + 1] + '\n  ]\n}'
        
        data = json.loads(text)
        queries = data.get("queries", data.get("expanded_queries", []))
        
        normalized = []
        for q in queries:
            normalized.append({
                "query": q.get("q", q.get("query", "")),
                "type": q.get("type", ""),
                "intent": q.get("intent", q.get("user_intent", "")),
                "reasoning": q.get("why", q.get("reasoning", ""))
            })
        
        return {
            "count": data.get("count", len(normalized)),
            "reasoning": data.get("reasoning", ""),
            "queries": normalized
        }
    except Exception as e:
        st.error(f"❌ {e}")
        return None

# Main execution
if st.sidebar.button(t('analyze_btn'), type="primary"):
    if not user_query.strip():
        st.warning(t('enter_query_warning'))
        st.stop()
    
    # Add to history
    st.session_state.query_history.append({
        'query': user_query,
        'timestamp': datetime.now().isoformat()
    })
    
    is_complex = t('mode_complex') in mode
    
    with st.spinner(t('analyzing').format(model=model_name)):
        result = generate_queries(user_query, is_complex, model_name)
    
    if not result:
        st.stop()
    
    st.success(t('generated_success').format(count=len(result['queries'])))
    
    # Metrics
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric(t('target_count'), result['count'])
    with col2:
        st.metric(t('generated_count'), len(result['queries']))
    with col3:
        match_pct = (len(result['queries']) / result['count'] * 100) if result['count'] > 0 else 0
        st.metric(t('match_rate'), f"{match_pct:.0f}%")
    
    # AI Analysis
    st.markdown(f"### 🧠 {t('ai_analysis')}")
    st.info(result['reasoning'])
    
    # Distribution
    df = pd.DataFrame(result['queries'])
    type_counts = df['type'].value_counts()
    
    st.markdown(f"### 📊 {t('query_distribution')}")
    col1, col2 = st.columns([1, 2])
    with col1:
        st.dataframe(
            type_counts.reset_index().rename(columns={'index': t('type_header'), 'type': t('count_header')}),
            hide_index=True,
            use_container_width=True
        )
    with col2:
        st.bar_chart(type_counts)
    
    # All queries table
    st.markdown(f"### 📋 {t('all_queries')}")
    st.dataframe(
        df,
        use_container_width=True,
        height=min(len(df) * 35 + 38, 600),
        column_config={
            "query": st.column_config.TextColumn(t('query_column'), width="large"),
            "type": st.column_config.TextColumn(t('type_column'), width="small"),
            "intent": st.column_config.TextColumn(t('intent_column'), width="medium"),
            "reasoning": st.column_config.TextColumn(t('reasoning_column'), width="medium")
        }
    )
    
    # Export
    col1, col2 = st.columns(2)
    with col1:
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button(
            t('download_csv'),
            data=csv,
            file_name=f"tororank_{user_query[:30].replace(' ', '_')}.csv",
            mime="text/csv"
        )
    with col2:
        json_export = json.dumps(result, indent=2, ensure_ascii=False)
        st.download_button(
            t('download_json'),
            data=json_export,
            file_name=f"tororank_{user_query[:30].replace(' ', '_')}.json",
            mime="application/json"
        )

# Footer
st.markdown(f"""
<div class="toro-footer">
    <div style="font-size: 1.2rem; font-weight: 600; color: #00C4D4; margin-bottom: 0.5rem;">TORO RANK</div>
    <p>{t('footer_tools')}</p>
    <p style="margin-top: 1rem;">
        <a href="https://tororank.com" target="_blank">tororank.com</a>
    </p>
    <p style="font-size: 0.8rem; color: #64748b; margin-top: 1.5rem;">
        {t('footer_privacy')}
    </p>
</div>
""", unsafe_allow_html=True)
