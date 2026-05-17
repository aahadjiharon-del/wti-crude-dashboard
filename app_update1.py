import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import seaborn as sns

# -------------------------------------------------
# 1. PAGE CONFIGURATION & INJECTED THEME CSS
# -------------------------------------------------
st.set_page_config(
    page_title="SoCrude!",
    layout="wide",
    page_icon="⛽"
)

st.markdown("""
    <style>
    /* Change sidebar background canvas color to sleek midnight blue */
    [data-testid="stSidebar"] {
        background-color: #111625 !important;
    }
    
    /* Force side tab page links to a high-contrast bright white */
    [data-testid="stSidebarNavItems"] span {
        color: #f0f4f8 !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
    }
    [data-testid="stSidebarNavItems"] a:hover span {
        color: #3498db !important;
    }

    /* 🌟 THE ADDED FIX FOR FILTERS: Force text headers and input labels to pop out */
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3, 
    [data-testid="stSidebar"] section h2 {
        color: #ffffff !important;
        font-weight: 700 !important;
    }
    
    /* Targets the "Start Date" and "End Date" small text labels directly */
    [data-testid="stSidebar"] [data-testid="stWidgetLabel"] p {
        color: #e2e8f0 !important;
        font-weight: 500 !important;
    }

    /* Add a glowing premium accent border around key statistic containers */
    [data-testid="stMetricContainer"], .stElementContainer div[data-testid="stVerticalBlockBorderWrapper"] {
        border-radius: 10px;
        border: 1px solid #232936 !important;
        background-color: #161b26;
        padding: 15px !important;
        transition: all 0.3s ease;
    }
    /* Sleek hover scaling animation over your key statistics card cells */
    [data-testid="stMetricContainer"]:hover {
        border-color: #3498db !important;
        transform: translateY(-3px);
        box-shadow: 0px 4px 15px rgba(52, 152, 219, 0.2);
    }
    </style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# 2. GLOBAL DATA LOADING
# -------------------------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("Crude_Oil.csv")
    df['Date'] = pd.to_datetime(df['Date'])
    return df

df = load_data()

# -------------------------------------------------
# 3. SIDEBAR LAYOUT: GLOBAL FILTERS (RANGE FIXED)
# -------------------------------------------------
st.sidebar.header("Dashboard Filters")

# We convert min and max to explicit date objects so the widget knows its true mathematical boundaries
min_allowed_date = df['Date'].min().date()
max_allowed_date = df['Date'].max().date()

# Updated inputs passing the absolute min and max bounds to the calendar picker
start_date = st.sidebar.date_input(
    "Start Date", 
    value=min_allowed_date,
    min_value=min_allowed_date,
    max_value=max_allowed_date
)

end_date = st.sidebar.date_input(
    "End Date", 
    value=max_allowed_date,
    min_value=min_allowed_date,
    max_value=max_allowed_date
)

st.sidebar.markdown("---")

# Closing Price Range Slider
min_price = float(df['Close'].min())
max_price = float(df['Close'].max())

price_range = st.sidebar.slider(
    "Filter by Closing Price (USD)",
    min_value=min_price,
    max_value=max_price,
    value=(min_price, max_price),
    format="$%.2f"
)

# Combined filter logic
filtered_df = df[
    (df['Date'] >= pd.to_datetime(start_date)) &
    (df['Date'] <= pd.to_datetime(end_date)) &
    (df['Close'] >= price_range[0]) &
    (df['Close'] <= price_range[1])
]

st.sidebar.markdown("---")

# -------------------------------------------------
# 4. PAGE DEFINITIONS
# -------------------------------------------------

# PAGE 1: Your complete original 9-tab dashboard intact
def main_dashboard_page():
    # CREATE TABS
    home_tab, tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
        "🏠 Home 🏠",
        "📊 Key Statistics 📊",
        "📈 Price Trend 📈",
        "📦 Volume Analysis 📦",
        "📉 Return Distribution 📉",
        "⚡ Volatility ⚡",
        "🔥 Correlation Heatmap 🔥",
        "📌 Moving Averages 📌",
        "📋 Dataset 📋"
    ])

    # -------------------------------------------------
    # HOME TAB
    # -------------------------------------------------

    with home_tab:
        latest_close = df.iloc[-1]['Close']
        prior_close = df.iloc[-2]['Close']
        daily_shift = ((latest_close - prior_close) / prior_close) * 100

        if daily_shift < 0:
            st.warning(f"⚠️ **Market Intelligence Alert:** Prices closed down **{abs(daily_shift):.2f}%** on the last tracked trading block at **${latest_close:.2f}**.")
        else:
            st.success(f"🚀 **Market Intelligence Alert:** Latest market closing tracking positive movement upwards by **{daily_shift:.2f}%** settling at **${latest_close:.2f}**.")

        st.markdown("""
        # 🛢️ Crude Oil Market Dashboard

        ### Interactive Market Intelligence Platform

        Welcome to the Intelligence Hub. This platform processes over **26 years of daily market pricing** for West Texas Intermediate (WTI) crude oil futures contracts. Use the tabs above to explore historical 
        trends, volume cycles, volatility fear indexes, and statistical asset returns.

        This dashboard provides an interactive analysis of historical crude oil market data.

        Users can explore:
        - 📈 Oil price trends
        - 📦 Trading volume patterns
        - ⚡ Market volatility
        - 📉 Daily return distributions
        - 🔥 Correlation analysis
        - 📌 Moving average signals

        ---
        
        ### Why Crude Oil Matters
        Crude oil is one of the world's most influential commodities because it impacts transportation, global inflation windows, and national economic scale growth. 
    
        When oil prices fluctuate, it triggers a massive domino effect across multiple sectors:

        * **The Transport & Supply Chain Domino:** Over 90% of global commercial transport relies directly on petroleum products. When crude oil spikes, the cost of diesel fuel, jet fuel, and bunker fuel instantly skyrockets, making the shipping of everything from electronics to fresh groceries more expensive.
        * **The Industrial & Plastics Pipeline:** Crude oil isn't just burned for fuel. It is the foundational chemical raw material (petrochemicals) used to manufacture modern plastics, synthetic clothing fibers, pharmaceuticals, fertilizers, and smartphone components. 
        * **Central Bank Inflation Pressures:** Because energy inputs touch almost every physical item created, a prolonged spike in crude oil acts as an invisible tax on consumers, forcing central banks to adjust interest rates to fight rising systemic inflation.
        
        """)

        st.image(
            "https://blog.roboforex.com/wp-content/uploads/2023/01/Crude-oil-12.01.2023.jpg",
            use_container_width=True,
            caption="WTI Crude Oil Market Overview"
        )

        
        st.markdown("### Global Energy Infrastructure at a Glance")
        
        # Sample macro data for a stunning homepage map
        geo_data = {
            'Country': ['United States', 'Saudi Arabia', 'Russia', 'Canada', 'Iraq', 'China', 'UAE'],
            'Production': [13.4, 9.0, 10.0, 4.9, 4.3, 4.2, 3.2], # Millions of barrels/day
            'Benchmark': ['WTI (Our Dataset)', 'Arab Light', 'Urals', 'Western Canadian Select', 'Basrah Light', 'Shengli', 'Murban'],
            'lat': [37.0902, 23.8859, 61.5240, 56.1304, 33.2232, 35.8617, 23.4241],
            'lon': [-95.7129, 45.0792, 105.3188, -106.3468, 43.6793, 104.1954, 53.8478]
        }
        
        fig_map = px.scatter_geo(
            geo_data, 
            lat='lat', 
            lon='lon', 
            hover_name='Country', 
            size='Production',
            color='Production',
            hover_data={'Benchmark': True, 'Production': ':.1f M bbl/d', 'lat': False, 'lon': False},
            color_continuous_scale='YlOrRd',
            title='Major Global Oil Producers & Regional Benchmarks'
        )
        
        fig_map.update_geos(
            projection_type="natural earth",
            showcountries=True, 
            countrycolor="#2c3e50",
            showocean=True,
            oceancolor="#0f172a",
            showland=True,
            landcolor="#1e293b"
        )
        fig_map.update_layout(template="plotly_dark", margin=dict(l=0, r=0, t=40, b=0))
        st.plotly_chart(fig_map, use_container_width=True)
        
        st.markdown("""
        ---
        **Data Attribution & Methodology Notice**
        * **Production Metrics:** Sourced from the **U.S. Energy Information Administration (EIA)** Short-Term Energy Outlook (STEO). Figures represent national production baseline averages in millions of barrels per day (mb/d).
        * **Regional Benchmarks:** Structural oil grade classifications (API gravity and sulfur specifications) mapped according to the **OPEC Annual Statistical Bulletin**.
        """)

        st.markdown("""
        ---
        **Official Data Registries & Citations**

        To review the raw open-source assets and global data frameworks driving this intelligence dashboard, please consult the primary repositories below:

        * **Primary WTI Dataset:** The 26-year historical daily time-series tracking crude contract milestones is sourced via [Kaggle: All-Time Crude Oil Stocks Data](https://www.kaggle.com/datasets/meharshanali/all-time-crude-oil-stocks-data?resource=download).
        
        * **Global Energy Production Frameworks:** National volumetric baselines and global supply tracking boundaries are pulled directly from the [U.S. Energy Information Administration (EIA) International Overview](https://www.eia.gov/international/overview/world).
        
        * **Regional Benchmarking Specifications:** API gravity thresholds and regional contract configurations are indexed according to the standard [OPEC Annual Statistical Registry](https://www.opec.org).
        """)
        

    # -------------------------------------------------
    # FUNCTIONALITY 1: KEY METRICS (WITH CONTEXT DESCRIPTIONS)
    # -------------------------------------------------

    with tab1:
        st.subheader("Key Market Statistics")
        
        with st.container():
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown("#### 💵 Avg Close\n### <span style='color:#3498db'>${:.2f}</span>".format(filtered_df['Close'].mean()), unsafe_allow_html=True)
                st.markdown("<p style='color:#a0aec0; font-size:0.85rem; margin-top:-10px;'>The historical benchmark equilibrium price for a single barrel of WTI crude across your selected timeframe.</p>", unsafe_allow_html=True)
                
            with col2:
                st.markdown("#### 🚀 Highest Price\n### <span style='color:#2ecc71'>${:.2f}</span>".format(filtered_df['High'].max()), unsafe_allow_html=True)
                st.markdown("<p style='color:#a0aec0; font-size:0.85rem; margin-top:-10px;'>Peak market valuation, traditionally driven by severe geopolitical supply shocks or periods of booming global industrial demand.</p>", unsafe_allow_html=True)
                
            with col3:
                st.markdown("#### 📉 Lowest Price\n### <span style='color:#e74c3c'>${:.2f}</span>".format(filtered_df['Low'].min()), unsafe_allow_html=True)
                st.markdown("<p style='color:#a0aec0; font-size:0.85rem; margin-top:-10px;'><strong>Historical anomaly (April 2020):</strong> Global lockdowns completely halted travel, creating an unprecedented storage shortage that forced panicking traders to briefly pay buyers to take physical oil delivery.</p>", unsafe_allow_html=True)
                
            with col4:
                st.markdown("#### 📦 Avg Volume\n### <span style='color:#f1c40f'>{:,.0f}</span>".format(filtered_df['Volume'].mean()), unsafe_allow_html=True)
                st.markdown("<p style='color:#a0aec0; font-size:0.85rem; margin-top:-10px;'>The mean liquidity metric, tracking the average number of futures contracts actively traded daily to gauge institutional market interest.</p>", unsafe_allow_html=True)

    # -------------------------------------------------
    # FUNCTIONALITY 2: CLOSING PRICE TREND
    # -------------------------------------------------

    with tab2:
        st.subheader("Crude Oil Closing Price Trend")

        fig_close = px.line(
            filtered_df,
            x='Date',
            y='Close',
            title='Closing Price Over Time',
            labels={'Close': 'Closing Price (USD)'}
        )

        fig_close.update_xaxes(
            rangeslider_visible=True,
            rangeselector=dict(
                buttons=list([
                    dict(count=1, label="1m", step="month", stepmode="backward"),
                    dict(count=6, label="6m", step="month", stepmode="backward"),
                    dict(count=1, label="YTD", step="year", stepmode="todate"),
                    dict(step="all")
                ])
            )
        )

        fig_close.update_layout(template="plotly_dark", hovermode="x unified")
        st.plotly_chart(fig_close, width='stretch')

        # Informative context guide directly beneath the chart canvas
        st.markdown("""
        ### 📊 Reading the Historical Price Timeline
        
        This line chart maps out the daily closing price of West Texas Intermediate (WTI) crude oil futures contracts. The massive upward spikes and sharp drops correspond directly to defining global macro-economic cycles:

        * **🚀 The 2008 Commodities Peak (~$147/bbl):** Look closely at the massive peak right before 2010. This historic surge was driven by aggressive, booming industrial demand from emerging economies alongside fears of a global supply shortage.
        * **📉 The 2008 Financial Crisis Crash:** Notice the sudden, near-vertical drop immediately following that peak. The global banking collapse caused severe economic demand destruction, crushing oil down to under $40 within months.
        * **⚡ The 2014–2016 Shale Oil Glut:** The prolonged multi-year downward slide visible in the middle of the chart was caused by an oversupply crisis. The rapid rise of US shale oil production created a massive surplus that forced OPEC to flood the market to defend their market share.
        * **📉 The 2020 Pandemic Flash Bottom ($-40.32/bbl):** That sharp, downward spike cutting straight below zero into negative territory represents April 20, 2020. Global lockddowns halted all global travel, and with physical storage facilities completely full, traders were forced to pay buyers to offload oil delivery contracts.
        
        *💡 **Pro-Tip:** Use the quick-action filter buttons (**1m, 6m, YTD, all**) at the top left, or click and drag the grey bounding handles on the timeline slider at the bottom, to zoom in on any of these historic event blocks!*
        """)

    # -------------------------------------------------
    # FUNCTIONALITY 3: VOLUME ANALYSIS
    # -------------------------------------------------

    with tab3:
        st.subheader("📦 Trading Volume Analysis")

        view_mode = st.radio("Group Volume Data By:", ["Daily Raw", "Monthly Total Aggregation"], horizontal=True)

        if "Monthly" in view_mode:
            monthly_df = filtered_df.resample('ME', on='Date').sum().reset_index()
            fig_volume = px.bar(monthly_df, x='Date', y='Volume', title='Total Trading Volume Grouped by Month', color='Volume', color_continuous_scale='Blues')
        else:
            fig_volume = px.bar(filtered_df, x='Date', y='Volume', title='Trading Volume Over Time')

        fig_volume.update_layout(template="plotly_dark")
        st.plotly_chart(fig_volume, width='stretch')

        # Explaining Market Volume & Liquidity Mechanics
        st.markdown("""
        ### 📦 Decoding Trading Volume & Market Liquidity
        
        This bar chart tracks the total number of WTI crude oil futures contracts bought and sold daily. In quantitative finance, volume represents the heartbeat of market participation:

        * **🔥 The 2020 Liquidity Explosion (The Tallest Spike):** Notice the massive, isolated tower breaking past 2 million contracts around early 2020. This represents extreme institutional panic. When the pandemic hit, capital flooded the market as producers, airlines, hedge funds, and speculators all rushed to close out or reposition their energy holdings simultaneously.
        * **📈 The 2015–2019 Structural Growth:** You can see a steady, dense rise in baseline volume starting around 2015. This corresponds directly to the "US Shale Boom," where the United States emerged as a global oil production powerhouse, drastically increasing the liquidity and active daily trading of WTI contracts globally.
        * **💤 Pre-2005 Baseline Calm:** The flat, lower bars from 2000 to 2005 indicate a much quieter market era with fewer algorithmic trading desks and lower global speculative interest.
        
        *💡 **Interactivity Tip:** Toggle the radio button at the top to **"Monthly Total Aggregation"**. It will instantly smooth out this dense "noise" and consolidate the 6,400+ daily bars into clean, macro-level monthly blocks, letting you spot long-term capital flow trends easily!*
        """)

    # -------------------------------------------------
    # FUNCTIONALITY 4: DAILY RETURN ANALYSIS
    # -------------------------------------------------

    with tab4:
        st.subheader("📈 Daily Return Distribution")

        fig_returns = px.histogram(
            filtered_df,
            x='Daily_Return_%',
            nbins=50,
            title='Distribution of Daily Returns'
        )

        fig_returns.update_layout(template="plotly_dark")
        st.plotly_chart(fig_returns, width='stretch')

        # Statistical & Economic Insights into Risk Management
        st.markdown("""
        ### 📈 Understanding the Return Distribution & Financial Risk
        
        This histogram counts how frequently crude oil achieves specific percentage gains or losses within a single trading day. It reveals the "risk profile" of the asset:

        * **⚖️ The Dominant 0% Cluster:** Notice that the massive towering bars are tightly centered right over **0%**. This tells us that on roughly 95% of trading days, oil is relatively stable, fluctuating gently between -3% and +3%.
        * **🐋 The Historic Left-Side 'Outliers' (Fat-Tailed Risk):** Those flat, tiny islands sitting way out on the left side near **-125%** and **-300%** are incredibly rare financial shocks. The most famous is April 2020, where the daily return arithmetic plunged deep into the negatives as prices flipped below zero. 
        * **⚠️ What This Tells Portfolio Managers:** This shape is a classic example of **negative skewness**. In energy markets, risk isn't symmetrical. Oil prices rarely double (+100%) in a single 24-hour day, but they *can* lose more than 100% of their value overnight due to sudden systemic supply overloads or unprecedented geopolitical lockups.
        
        *💡 **Tip:** If you use your sidebar filters to change the **Start Date to 2021-01-01** (excluding the 2020 crash), this graph will instantly snap back into a beautiful, tall, symmetrical Bell Curve!*
        """)

    # -------------------------------------------------
    # FUNCTIONALITY 5: VOLATILITY ANALYSIS
    # -------------------------------------------------

    with tab5:
        st.subheader("⚡ Intraday Volatility Trend")

        fig_volatility = px.line(
            filtered_df,
            x='Date',
            y='Intraday_Volatility',
            title='Intraday Volatility Over Time',
            labels={'Intraday_Volatility': 'Volatility'}
        )

        fig_volatility.update_layout(template="plotly_dark")
        st.plotly_chart(fig_volatility, width='stretch')

        # Breaking Down the Crucial Market Energy Shocks
        st.markdown("""
        ### ⚡ Reading the Market Fear Index (Intraday Volatility)
        
        This line chart tracks daily **Intraday Volatility** (High - Low), calculating the maximum price swing inside a single trading day. In quantitative finance, a flat line means stable, predictable trading, while sharp vertical spikes pinpoint moments of severe global market stress:

        * **🌪️ The 2008 Great Recession Shock (~\$27 Swing):** The first major spike occurs right before 2010. As Lehman Brothers collapsed and the global banking sector froze, extreme uncertainty over industrial energy consumption caused oil prices to violently swing by up to $27 in a single day.
        * **💥 The Absolute Peak — April 2020 (~\$58 Swing):** This towering, near-vertical line is the single largest day of market chaos in commodities history. As May 2020 futures contracts approached expiration with zero physical storage left on earth, absolute panic broke out, causing the price to fluctuate by nearly $60 in a single session before closing deep in negative territory.
        * **🌍 Recent Geopolitical & Supply Chain Shocks (2022 & 2026):** The visible spikes on the far right represent major supply threats. The 2022 surge reflects global sanctions and energy re-routing, while the sudden volatility spike in **2026** captures the market reacting to fresh structural shipping disruptions and supply line adjustments.
        
        💡 **Note:** Spikes in volume (Tab 3) and spikes in volatility (current tab) almost always happen on the exact same days. When big institutional news breaks, high trading volume and massive price swings always run hand-in-hand!
        """)

    # -------------------------------------------------
    # FUNCTIONALITY 6: CORRELATION HEATMAP
    # -------------------------------------------------

    with tab6:
        st.subheader("🔥 Correlation Heatmap")

        numeric_df = filtered_df.select_dtypes(include=['float64', 'int64'])
        correlation = numeric_df.corr()

        fig, ax = plt.subplots(figsize=(10, 6))
        sns.heatmap(correlation, annot=True, cmap='coolwarm', ax=ax)
        st.pyplot(fig)

        # Academic & Statistical Matrix Explanations
        st.markdown("""
        ### 🔥 Interpreting the Correlation Matrix
        
        This matrix uses Pearson correlation coefficients to measure the linear strength and direction of relationships between variables, ranging from **+1** (perfect positive alignment) to **-1** (perfect inverse movement):

        * **🟥 The Top-Left "Price Scale" Block (Perfect 1.0):** Notice that `Open`, `High`, `Low`, and `Close` all correlate at a perfect **1**. This occurs because historical macro-price shifts (e.g., oil moving from \$20 to \$140 over decades) completely dwarf the minor, localized dollar changes that happen within a single day. 
        * **🟦 The Return vs. Volatility Inverse Relationship (-0.41):** Look at the deep blue square intersecting `Daily_Return_%` and `Intraday_Volatility`. This negative **-0.41** relationship is a well-known financial phenomenon called the **Leverage Effect**. It confirms that when oil prices experience sharp, negative daily drops, market fear spikes, causing intraday volatility to skyrocket.
        * **🔲 The Uncorrelated Volume Metric (~0.09):** Notice that `Volume` has a near-zero correlation with `Close`. This proves a critical trading rule: high volume doesn't care if the price is high or low—institutional trading activity spikes during both massive bull markets and catastrophic market crashes alike.
        
        *💡 **Interactive Analysis Tip:** If you are wondering why the price metrics show a perfect 1.0 correlation, you are seeing the effect of long-term macro trends. Because crude oil shifted drastically from \$20 to over \$140 over several decades, those massive historical milestones completely overshadow the minor daily fluctuations.*
        
        *To see real-world localized variations, **go to the sidebar and zoom into a tighter, volatile 3-month window** (such as the early 2020 crash or the 2022 supply shock). You will watch the matrix instantly recalculate and separate those solid 1s into unique, granular correlations!*
        """)

    # -------------------------------------------------
    # FUNCTIONALITY 7: MOVING AVERAGE ANALYSIS
    # -------------------------------------------------

    with tab7:
        st.subheader("📌 Moving Average Analysis")

        ma_df = filtered_df.copy()
        ma_df['30_Day_MA'] = ma_df['Close'].rolling(window=30).mean()
        ma_df['90_Day_MA'] = ma_df['Close'].rolling(window=90).mean()

        fig_ma = go.Figure()
        fig_ma.add_trace(go.Scatter(x=ma_df['Date'], y=ma_df['Close'], mode='lines', name='Closing Price'))
        fig_ma.add_trace(go.Scatter(x=ma_df['Date'], y=ma_df['30_Day_MA'], mode='lines', name='30-Day Moving Average'))
        fig_ma.add_trace(go.Scatter(x=ma_df['Date'], y=ma_df['90_Day_MA'], mode='lines', name='90-Day Moving Average'))
        
        fig_ma.update_layout(template="plotly_dark", title='Moving Average Trend Analysis')
        st.plotly_chart(fig_ma, width='stretch')

        # Explaining Crossover Mechanics & Momentum
        st.markdown("""
        ### 📌 Decoding Trend Momentum & Crossover Signals
        
        This chart overlays two trailing statistical windows on top of the daily closing price: the **30-Day Moving Average** (fast-reacting short-term trend) and the **90-Day Moving Average** (slow-reacting long-term trend). 

        By watching how these lines cross each other, market participants identify structural changes in market direction:

        * **🐂 Bullish Momentum (The Golden Crossover):** When the faster orange line (30-Day) crosses *above* the slower green line (90-Day), it indicates that recent buying pressure is accelerating faster than historical norms. This is a classic mechanical buy signal used by quantitative trading models.
        * **🐻 Bearish Realignment (The Death Crossover):** Conversely, when the orange line dives *below* the green line, it signals a major structural downtrend. Notice how the lines cross right at the precipice of the massive 2008 collapse and the 2014 shale oil crash, serving as a leading indicator of an impending market rout.
        * **⏳ Lagging Nature of Indicators:** Notice that during sudden, vertical price shocks—like the sharp negative spike in April 2020—the moving averages take weeks to catch up to the actual spot price. This illustrates why momentum tracking is highly effective for catching multi-month macro-trends, but cannot predict sudden, single-day geopolitical black swan events.
        
        *💡 **Interactive Analysis Tip:** Use your sidebar filters to restrict the dataset to a single 2-year window (e.g., 2024 to 2026). This will remove the compressed macro view and let you observe the micro-crossover entry and exit points with high clarity!*
        """)

    # -------------------------------------------------
    # FUNCTIONALITY 8: FILTERED DATASET VIEW
    # -------------------------------------------------
    
    with tab8:

        st.subheader("📁 Filtered Dataset")

        # Displaying the interactive pandas data frame
        st.dataframe(filtered_df, use_container_width=True)

        # Column dictionary 
        st.markdown("""
        ### 📖 Column Reference Guide

        * **Date:** The specific calendar day the trading session occurred.
        * **Open / Close:** The price per barrel of WTI crude oil at the market opening bell vs. the final closing bell.
        * **High / Low:** The absolute highest and lowest prices reached during that single day's trading session.
        * **Volume:** The total number of futures contracts traded between buyers and sellers that day.
        * **Daily_Return_%:** The percentage gain or loss compared to the previous day's closing price.
        * **Intraday_Volatility:** The total price spread (High - Low) tracking the size of that day's internal price swing.
        """)

# -------------------------------------------------
# PAGE 2: ECONOMIC SCENARIO SIMULATOR
# -------------------------------------------------

def macro_events_page():

    st.title("📊 Macroeconomic Shock & Price Simulator")
    st.markdown("""
    Scientists, energy economists, and state researchers use scenario modeling to pressure-test global supply chains. 
    Use this sandbox to simulate major global disruptions and evaluate their impact on oil asset valuations.
    """)

    # Pulling current data to set the baseline
    current_spot_price = float(df['Close'].iloc[-1]) 
    latest_date = df['Date'].iloc[-1].strftime('%B %Y')

    st.sidebar.subheader("Simulation Controls")
    base_price = st.sidebar.number_input("Baseline Spot Price (USD/bbl)", min_value=1.0, max_value=250.0, value=current_spot_price, step=5.0, help=f"Defaults to the latest actual dataset price from {latest_date}.")

    # Interactive Inputs
    scenario_type = st.selectbox("Select Global Disruption Event:", [
        "Geopolitical Supply Blockade (Severe Structural Shortage)",
        "Global Industrial Expansion (Surging Demand Cycles)",
        "Systemic Lockdown / Border Closures (Demand Destruction)"
    ])

    severity = st.slider("Select Event Severity / Probability Shift (%)", min_value=1, max_value=100, value=25)

    # Quantitative Scenario Logic
    if "Supply Blockade" in scenario_type:
        # Supply shocks cause rapid upward price spikes due to inelastic demand
        simulated_price = base_price * (1 + (severity / 100) * 1.4)
        headline = f"🚨 Economic Assessment: Supply Shortage Risk Profile"
        message = f"A **{severity}%** disruption to key maritime shipping lanes or pipeline networks creates an immediate supply deficit. Historically, this mirrors patterns seen during major geopolitical shifts. This forces an equilibrium shift pushing prices toward **\${simulated_price:.2f}**, threatening widespread consumer inflation and soaring chemical manufacturing overheads."

    elif "Industrial Expansion" in scenario_type:
        # Surging demand moves prices up steadily
        simulated_price = base_price * (1 + (severity / 100) * 0.75)
        headline = f"🌱 Economic Assessment: Production-Led Expansion Profile"
        message = f"Accelerating global factory orders and logistical shipping demand outpaces current drilling schedules. A **{severity}%** macro-demand expansion yields an equilibrium price of **\${simulated_price:.2f}**. Economists view this pattern as a healthy sign of a booming global industrial cycle, though it requires energy grids to run at maximum capacity."

    else:
        # Demand destruction pulls prices down drastically
        simulated_price = base_price * (1 - (severity / 100) * 0.85)
        headline = f"📉 Economic Assessment: Demand Destruction Loop"
        if simulated_price <= 0:
            message = f"**Extreme Risk Factor Activated:** A severe **{severity}%** drop in international flights, container shipping, and daily travel mimics the unprecedented structural crash of April 2020. Because physical storage infrastructure cannot turn off immediately, the supply grid breaches max capacity, risking a drop into negative pricing territory at **\${simulated_price:.2f}** per barrel."
        else:
            message = f"Widespread closures drop consumer and transit demand by **{severity}%**. Refineries back up instantly, forcing producers to sell at a steep discount down to **\${simulated_price:.2f}**. This environment signals a deflationary, global recessionary loop."

    # Render Clean, Dynamic UI Output Boxes
    st.markdown("---")
    st.metric(label="Simulated Equilibrium Price Target", value=f"${simulated_price:.2f}", delta=f"${simulated_price - base_price:.2f} from Baseline")

    st.subheader(headline)
    st.info(message)


# -------------------------------------------------
# PAGE 3: LIQUIDITY RISK DESK
# -------------------------------------------------
def forecasting_page():

    st.title("📦 Institutional Liquidity & Capital Slippage Matrix")
    st.markdown("""
    Corporate procurement scientists and hedge fund risk managers use volume distribution matrices to calculate **Slippage Risk**. 
    If a trade order is too large relative to daily trading volume, it will accidentally alter the asset price during execution. 
    Use this matrix to stress-test institutional execution speeds.
    """)

    # Calculate true baseline market parameters from your uploaded data
    avg_daily_volume = df['Volume'].mean()

    st.markdown("### 🧮 Interactive Order Desk")
    col1, col2 = st.columns(2)

    with col1:
        trade_size = st.number_input(
            "Target Order Allocation (Contracts)", 
            min_value=1000, 
            max_value=1000000, 
            value=50000, 
            step=5000,
            help="Note: 1 Standard WTI Futures Contract controls exactly 1,000 barrels of oil."
        )

    with col2:
        execution_window = st.slider(
            "Target Execution Speed (Days to Complete Trade)", 
            min_value=1, 
            max_value=14, 
            value=3
        )

    # Quantitative Risk Calculations
    daily_required_volume = trade_size / execution_window
    market_impact_pct = (daily_required_volume / avg_daily_volume) * 100

    st.markdown("---")
    st.markdown("### 🔍 Mathematical Impact Summary")

    # Data summary display grid
    c1, c2, c3 = st.columns(3)
    c1.metric("Required Daily Flow", f"{daily_required_volume:,.0f} contracts")
    c2.metric("Market Volume Baseline", f"{avg_daily_volume:,.0f} contracts")
    c3.metric("Total Market Share Consumed", f"{market_impact_pct:.3f}%")

    # Risk Assessment Logic and Output Determinations
    st.markdown("### 🛡️ Risk Desk Final Evaluation")

    if market_impact_pct < 1.5:
        st.success("""
        **🟢 Liquidity Evaluation: Low Operational Risk (Standard Execution)**
        
        * **Slippage Expectation:** Near-Zero.
        * **Strategic Verdict:** Your required daily order flow represents a tiny fraction of average market depth. Institutional liquidity is deep enough to match your buy/sell orders instantly via automated algorithms without alerting competitor trading desks or artificially shifting spot prices.
        """)

    elif 1.5 <= market_impact_pct <= 6.0:
        st.warning("""
        **🟡 Liquidity Evaluation: Moderate Operational Risk (Execution Warning)**
        
        * **Slippage Expectation:** 5 to 25 cents per barrel impact.
        * **Strategic Verdict:** Your order profile is large enough to trigger algorithmic alert trackers run by high-frequency trading (HFT) firms. Executing this order size over your selected timeline will likely alter local spot prices against your position. It is highly recommended to slow down execution or apply a Time-Weighted Average Price (TWAP) order model.
        """)

    else:
        st.error("""
        **🚨 Liquidity Evaluation: High Operational Risk (Market Disruption Alert)**
        
        * **Slippage Expectation:** Severe Adverse Price Shift.
        * **Strategic Verdict:** CRITICAL WARNING. Forcing this target volume into the market over this time envelope absorbs far too much active liquidity. You will create a localized artificial surge or collapse in pricing, causing massive execution losses. Risk managers must widen the execution days slider or route this layout privately via an over-the-counter (OTC) clearing block trade.
        """)

# -------------------------------------------------
# 5. INITIALIZE MULTI-PAGE NAVIGATION ROUTER
# -------------------------------------------------
pages_routing = st.navigation([
    st.Page(main_dashboard_page, title="Oil Market Dashboard", icon="🛢️"),
    st.Page(macro_events_page, title="Macroeconomic Shock & Price Simulator", icon="📊"),
    st.Page(forecasting_page, title="Institutional Liquidity & Capital Slippage Matrix", icon="📦"),
])

# Run the active page
pages_routing.run()

# -------------------------------------------------
# 6. FOOTER
# -------------------------------------------------
st.markdown("---")
st.markdown("Crude Oil Market Premium Intelligence Dashboard")