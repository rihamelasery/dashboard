import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from scipy import stats
import json

def generate_all_charts(df):
    """Generate all 18 interactive charts using Plotly"""
    charts = {'light': {}, 'dark': {}}
    
    prices = df['price'].values
    sales = df['sales'].values
    
    # All categories in correct order
    all_categories = ['PC', 'Phones', 'Tablets', 'Gaming Consoles', 'Headphones & Earbuds']
    regions = ['North America', 'Europe', 'Asia', 'South America', 'Africa']
    
    # Category colors - SPECIFIC ASSIGNMENTS
    category_colors = {
        'PC': "#3B82F6",                    
        'Phones': "#8B5CF6",                
        'Tablets': "#EC4899",               
        'Gaming Consoles': "#06B6D4",       
        'Headphones & Earbuds': "#22C55E"   
    }
    
    # Dark mode colors
    dark_category_colors = {
        'PC': '#F472B6',                    
        'Phones': '#60A5FA',                
        'Tablets': "#67E8F9",               
        'Gaming Consoles': "#A78BFA",       
        'Headphones & Earbuds': '#67e8f9'    
    }
    
    # Count products per category
    category_counts = []
    for cat in all_categories:
        category_counts.append(len(df[df['category'] == cat]))
        
    # Color schemes
    light_scheme = {
        'primary': '#3B82F6',
        'secondary': '#0ea5e9',
        'tertiary': '#EC4899',
        'quaternary': '#06B6D4',
        'quinary': "#DA98BA",
        'plot_bg': '#ffffff',
        'paper_bg': '#f8f4ff',
        'text': '#1a0e2e',
        'grid': '#e2e8f0',
        'line':'#1a0e2e'
    }
    
    dark_scheme = {
        'primary': '#A78BFA',
        'secondary': '#38bdf8',
        'tertiary': '#F472B6',
        'quaternary': '#67E8F9',
        'quinary': "#DA98BA",
        'plot_bg': '#1e293b',
        'paper_bg': "#212a0f",
        'text': '#f8fafc',
        'grid': "#41669A",
        'line':'#1a0e2e'
    }
    
    for mode, colors in [('light', light_scheme), ('dark', dark_scheme)]:
        used_cat_colors = category_colors if mode == 'light' else dark_category_colors
        
        # ========== 1. UNIVARIATE CHARTS ==========
        
        # 1.1 Price Distribution Histogram
        fig = go.Figure()
        fig.add_trace(go.Histogram(
            x=prices,
            nbinsx=15,
            marker_color=colors['primary'],
            marker_line_color='#1e293b' if mode == 'dark' else '#cbd5e1',
            marker_line_width=0.8,
            opacity=0.85,
            hovertemplate='Price: $%{x}<br>Count: %{y} products<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Price Distribution', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Price ($)', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Number of Products', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=420,
            xaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, showline=True),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, showline=True),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['uni_price'] = fig.to_json()
        
        # 1.2 Sales Distribution Histogram
        fig = go.Figure()
        fig.add_trace(go.Histogram(
            x=sales,
            nbinsx=12,
            marker_color=colors['quaternary'],
            marker_line_color='#1e293b' if mode == 'dark' else '#cbd5e1',
            marker_line_width=0.8,
            opacity=0.85,
            hovertemplate='Sales: %{x} units<br>Count: %{y} products<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Sales Distribution', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Sales (units)', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Number of Products', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=420,
            xaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, showline=True),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, showline=True),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['uni_sales'] = fig.to_json()
        
        # 1.3 Products by Category Pie Chart
        pie_labels = []
        pie_values = []
        for cat in all_categories:
            count = len(df[df['category'] == cat])
            if count > 0:
                pie_labels.append(cat)
                pie_values.append(count)
        pie_custom_colors = [
        '#60A5FA',  # Soft pink for PC
        '#A78BFA',  # Soft purple for Phones  
        '#F472B6',  # Soft blue for Tablets
        '#67E8F9',  # Soft green for Gaming Consoles
        '#4ADE80'   # Soft orange for Headphones & Earbuds
    ]
        
        
        fig = go.Figure(data=[go.Pie(
            labels=pie_labels,
            values=pie_values,
            hole=0.35,
            marker_colors=pie_custom_colors,
            textinfo='percent',
            textfont=dict(size=14, color='white'),
            insidetextorientation='radial',
            pull=[0.02, 0.02, 0.02, 0.05, 0.05],
            hovertemplate='<b>%{label}</b><br>Count: %{value} products<br>Share: %{percent}<extra></extra>'
        )])
        fig.update_layout(
            title=dict(text='Products by Category', font=dict(size=18, color=colors['primary'], weight='bold'), x=0.5),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            height=480,
            width=700,
            annotations=[
                dict(text=f'<b>Total: {len(df)} products</b>', x=0.5, y=0.5, font_size=14, font_color=colors['text'], showarrow=False)
            ],
            legend=dict(
                title=dict(text='<b>Category</b>', font=dict(color=colors['text'], size=12)),
                font=dict(color=colors['text'], size=11),
                orientation='v',
                yanchor='middle',
                y=0.5,
                xanchor='left',
                x=1.02,
                bgcolor=colors['plot_bg'],
                bordercolor=colors['grid'],
                borderwidth=1
            ),
            margin=dict(l=40, r=200, t=60, b=40)
        )
        charts[mode]['uni_pie'] = fig.to_json()
        
        # ========== 2. BIVARIATE CHARTS ==========
        
        # 2.1 Price vs Sales Scatter
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=prices,
            y=sales,
            mode='markers',
            marker=dict(size=10, color=prices, colorscale='blues', showscale=True, 
                       colorbar=dict(title="Price ($)", tickfont=dict(color=colors['text']))),
            text=df['category'],
            hovertemplate='<b>%{text}</b><br>Price: $%{x}<br>Sales: %{y} units<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Price vs Sales', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Price ($)', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Sales (units)', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=420,
            xaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, showline=True),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, showline=True),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['bi_scatter'] = fig.to_json()
        
        # 2.2 Sales by Category
        category_sales = []
        for cat in all_categories:
            category_sales.append(df[df['category'] == cat]['sales'].sum())
        
        sorted_pairs = sorted(zip(category_sales, all_categories), reverse=False)
        sorted_sales, sorted_cats = zip(*sorted_pairs)
        sorted_colors = [used_cat_colors[cat] for cat in sorted_cats]
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            y=list(sorted_cats),
            x=list(sorted_sales),
            orientation='h',
            marker_color=sorted_colors,
            marker_line_color='#1e293b' if mode == 'dark' else '#cbd5e1',
            marker_line_width=0.8,
            text=[f'{int(s)}' for s in sorted_sales],
            textposition='outside',
            textfont=dict(color=colors['text'], size=11),
            hovertemplate='<b>%{y}</b><br>Total Sales: %{x} units<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Total Sales by Category', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Total Sales (units)', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Category', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=450,
            xaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, showline=True),
            yaxis=dict(tickfont=dict(color=colors['text'], size=11), linecolor=colors['grid'], linewidth=1),
            margin=dict(l=60, r=60, t=60, b=60)
        )
        charts[mode]['bi_sales_by_cat'] = fig.to_json()
        
        # 2.3 Price by Category Boxplot
        fig = go.Figure()
        for cat in all_categories:
            cat_prices = df[df['category'] == cat]['price']
            if len(cat_prices) > 0:
                fig.add_trace(go.Box(
                    y=cat_prices,
                    name=cat,
                    marker_color=used_cat_colors[cat],
                    marker_line_color='#1e293b' if mode == 'dark' else '#cbd5e1',
                    marker_line_width=1,
                    line_color='#cbd5e1' if mode == 'dark' else '#1e293b',
                    line_width=1,
                    fillcolor=used_cat_colors[cat],
                    opacity=0.8,
                    boxmean='sd',
                    hovertemplate='<b>' + cat + '</b><br>Price: $%{y}<br>Median: $%{median:.0f}<extra></extra>'
                ))
        fig.update_layout(
            title=dict(text='Price Distribution by Category', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            yaxis_title=dict(text='Price ($)', font=dict(color=colors['text'], size=12)),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=520,
            xaxis=dict(tickfont=dict(color=colors['text'], size=11), tickangle=-15, linecolor=colors['grid'], linewidth=1),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, dtick=250, range=[0, 2200]),
            showlegend=False,
            margin=dict(l=60, r=60, t=80, b=80)
        )
        charts[mode]['bi_boxplot'] = fig.to_json()
        
        # ========== 3. MULTIVARIATE CHARTS ==========
        
        # 3.1 Sales by Category & Price Tier
        def get_tier(price):
            if price < 500: return 'Low (<$500)'
            elif price <= 1000: return 'Medium ($500-1000)'
            else: return 'High (>$1000)'
        
        df_copy = df.copy()
        df_copy['price_tier'] = df_copy['price'].apply(get_tier)
        
        fig = go.Figure()
        tier_colors = [colors['primary'], colors['tertiary'], colors['quaternary']]
        tier_names = ['Low (<$500)', 'Medium ($500-1000)', 'High (>$1000)']
        
        for idx, tier in enumerate(tier_names):
            tier_values = []
            for cat in all_categories:
                val = df_copy[(df_copy['category'] == cat) & (df_copy['price_tier'] == tier)]['sales'].sum()
                tier_values.append(val)
            fig.add_trace(go.Bar(
                x=all_categories,
                y=tier_values,
                name=tier,
                marker_color=tier_colors[idx],
                hovertemplate='<b>%{x}</b><br>Tier: ' + tier + '<br>Sales: %{y} units<extra></extra>'
            ))
        
        fig.update_layout(
            title=dict(text='Sales by Category & Price Tier', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Category', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Sales (units)', font=dict(color=colors['text'])),
            barmode='group',
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=450,
            xaxis=dict(tickfont=dict(color=colors['text'], size=10), tickangle=-15, linecolor=colors['grid'], linewidth=1),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True),
            legend=dict(font=dict(color=colors['text']), orientation='h', yanchor='bottom', y=1.02, xanchor='center', x=0.5),
            margin=dict(l=60, r=40, t=80, b=60)
        )
        charts[mode]['multi_grouped'] = fig.to_json()
        
        # 3.2 Correlation Matrix
        corr_matrix = df[['price', 'sales', 'rating']].corr()
        fig = go.Figure(data=go.Heatmap(
            z=corr_matrix.values,
            x=corr_matrix.columns,
            y=corr_matrix.columns,
            colorscale=[[0, '#b8d4f0'], [0.5, "#ffffff"], [1, '#f0b8d4']], 
            zmin=-1, zmax=1,
            text=corr_matrix.round(3).values,
            texttemplate='%{text}',
            textfont={"size": 14, "color": "black" if mode == 'light' else "black"},
            hovertemplate='<b>%{x}</b> vs <b>%{y}</b><br>Correlation: %{z:.3f}<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Correlation Matrix', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=450,
            width=550,
            xaxis=dict(tickfont=dict(color=colors['text'], size=12)),
            yaxis=dict(tickfont=dict(color=colors['text'], size=12)),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['multi_heatmap'] = fig.to_json()
        
        # 3.3 Category Radar
        fig = go.Figure()
        for i, cat in enumerate(all_categories):
            cat_data = df[df['category'] == cat]
            if len(cat_data) > 0:
                fig.add_trace(go.Scatterpolar(
                    r=[
                        (len(cat_data) / len(df)) * 100,
                        (cat_data['sales'].mean() / 300) * 100,
                        (cat_data['price'].mean() / 2000) * 100,
                        (cat_data['rating'].mean() / 5) * 100
                    ],
                    theta=['Product Count', 'Avg Sales', 'Avg Price', 'Avg Rating'],
                    fill='toself',
                    name=cat,
                    line_color=used_cat_colors[cat],
                    line_width=2,
                    hovertemplate='<b>%{theta}</b><br>Score: %{r:.1f}<extra></extra>'
                ))
        fig.update_layout(
            title=dict(text='Category Performance Radar', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 100], gridcolor=colors['quinary'], tickfont=dict(color=colors['line']), linecolor=colors['line']),
                angularaxis=dict(tickfont=dict(color=colors['text'], size=10), gridcolor=colors['line'], linecolor=colors['tertiary'])
            ),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=500,
            showlegend=True,
            legend=dict(font=dict(color=colors['text']), x=1.1, y=0.5),
            margin=dict(l=80, r=120, t=60, b=60)
        )
        charts[mode]['multi_radar'] = fig.to_json()
        
        # ========== 4. TEMPORAL CHARTS ==========
        days = np.arange(1, 31)
        daily_sales_sim = 150 + 30 * np.sin(days / 5) + np.random.normal(0, 20, 30)
        daily_sales_sim = np.maximum(daily_sales_sim, 50)
        
        # 4.1 30-Day Sales Trend
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=days,
            y=daily_sales_sim,
            mode='lines+markers',
            line=dict(color=colors['tertiary'], width=2.5),
            marker=dict(size=7, color=colors['tertiary']),
            fill='tozeroy',
            fillcolor=f'rgba(236,72,153,0.18)' if mode == 'light' else 'rgba(244,114,182,0.30)',
            hovertemplate='Day %{x}<br>Sales: %{y:.0f} units<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='30-Day Sales Trend', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Day', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Sales (units)', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=420,
            xaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, showline=True, dtick=5),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, showline=True),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['temp_daily'] = fig.to_json()
        
        # 4.2 Weekly Pattern
        weekly_data = [152, 168, 175, 182, 210, 278, 245]
        days_week = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=days_week,
            y=weekly_data,
            marker_color=colors['primary'],
            marker_line_color='#1e293b' if mode == 'dark' else '#cbd5e1',
            marker_line_width=0.8,
            text=weekly_data,
            textposition='outside',
            textfont=dict(color=colors['text']),
            hovertemplate='<b>%{x}</b><br>Avg Sales: %{y} units<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Weekly Sales Pattern', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Day of Week', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Average Sales (units)', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=420,
            xaxis=dict(tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['temp_weekly'] = fig.to_json()
        
        # 4.3 Moving Average
        moving_avg = np.convolve(daily_sales_sim, np.ones(7)/7, mode='valid')
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=days,
            y=daily_sales_sim,
            mode='lines+markers',
            name='Daily Sales',
            line=dict(color='#64748b', width=1.5),
            marker=dict(size=5, color='#64748b'),
            hovertemplate='Day %{x}<br>Sales: %{y:.0f} units<extra></extra>'
        ))
        fig.add_trace(go.Scatter(
            x=days[6:],
            y=moving_avg,
            mode='lines+markers',
            name='7-Day Moving Average',
            line=dict(color=colors['tertiary'], width=3),
            marker=dict(size=7, color=colors['tertiary']),
            hovertemplate='Day %{x}<br>7-Day Avg: %{y:.0f} units<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='7-Day Moving Average', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Day', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Sales (units)', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=420,
            xaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, dtick=5),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True),
            legend=dict(font=dict(color=colors['text']), x=0.02, y=0.98),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['temp_ma'] = fig.to_json()
        
        # ========== 5. SPATIAL CHARTS ==========
        
        # 5.1 Geographic Map
        fig = go.Figure()
        fig.add_trace(go.Scattergeo(
            lon=df['longitude'],
            lat=df['latitude'],
            mode='markers',
            marker=dict(size=12, color=df['sales'], colorscale='mint', showscale=True, 
                       colorbar=dict(title="Sales (units)", tickfont=dict(color=colors['text'])), 
                       line=dict(width=0.5, color='black')),
            text=df['name'],
            hovertemplate='<b>%{text}</b><br>Sales: %{marker.color} units<br>Location: (%{lat:.2f}, %{lon:.2f})<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Geographic Product Distribution', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            geo=dict(
                projection_type='natural earth', 
                showland=True, 
                landcolor="#538e73" ,
                coastlinecolor='black', 
                showocean=True, 
                oceancolor="#659ac6"
            ),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=500,
            margin=dict(l=40, r=40, t=60, b=40)
        )
        charts[mode]['spatial_map'] = fig.to_json()
        
        # 5.2 Sales by Region
        region_sales = df.groupby('region')['sales'].sum().sort_values()
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=region_sales.values,
            y=region_sales.index,
            orientation='h',
            marker_color=colors['quaternary'],
            marker_line_color='#1e293b' if mode == 'dark' else '#cbd5e1',
            marker_line_width=0.8,
            text=[f'{int(v)}' for v in region_sales.values],
            textposition='outside',
            textfont=dict(color=colors['text']),
            hovertemplate='<b>%{y}</b><br>Total Sales: %{x} units<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Sales by Region', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Total Sales (units)', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Region', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=420,
            xaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True),
            yaxis=dict(tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['spatial_region_bar'] = fig.to_json()
        
        # 5.3 Regional Market Share Pie
        fig = go.Figure(data=[go.Pie(
            labels=region_sales.index,
            values=region_sales.values,
            hole=0.4,
            marker_colors=['#3B82F6', '#8B5CF6',   '#EC4899',   '#06B6D4','#22C55E'],
            textinfo='label+percent',
            textfont=dict(size=13),
            insidetextorientation='radial',
            pull=[0.05, 0.05, 0.05, 0.05, 0.05],
            hovertemplate='<b>%{label}</b><br>Sales: %{value} units<br>Share: %{percent}<extra></extra>'
        )])
        fig.update_layout(
            title=dict(text='Regional Market Share', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=450,
            annotations=[
                dict(text=f'Total Sales: {int(region_sales.sum())} units', x=0.5, y=0.5, font_size=13, font_color=colors['text'], showarrow=False)
            ],
            legend=dict(font=dict(color=colors['text']), orientation='v', yanchor='middle', y=0.5, xanchor='left', x=1.02),
            margin=dict(l=40, r=200, t=60, b=40)
        )
        charts[mode]['spatial_pie'] = fig.to_json()
        
        # ========== 6. STATISTICAL CHARTS ==========
        
        # 6.1 Price Boxplot
        fig = go.Figure()
        fig.add_trace(go.Box(
            y=prices,
            name='Price Distribution',
            boxmean='sd',
            marker_color=colors['secondary'],
            marker_line_color='#1e293b' if mode == 'dark' else '#cbd5e1',
            marker_line_width=1,
            line_color='#cbd5e1' if mode == 'dark' else '#1e293b',
            line_width=1,
            fillcolor=colors['secondary'],
            opacity=0.8,
            hovertemplate='Price: $%{y}<br>Median: $%{median:.0f}<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Price Boxplot (5-Number Summary)', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            yaxis_title=dict(text='Price ($)', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=450,
            xaxis=dict(tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, dtick=250),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['stat_boxplot'] = fig.to_json()
        
        # 6.2 Q-Q Plot
        (osm, osr), (slope, intercept, r) = stats.probplot(prices, dist="norm")
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=osm,
            y=osr,
            mode='markers',
            marker=dict(color=colors['primary'], size=7),
            name='Sample Quantiles',
            hovertemplate='Theoretical: %{x:.3f}<br>Sample: %{y:.0f}<extra></extra>'
        ))
        fig.add_trace(go.Scatter(
            x=[np.min(osm), np.max(osm)],
            y=[np.min(osm) * slope + intercept, np.max(osm) * slope + intercept],
            mode='lines',
            line=dict(color=colors['quaternary'], width=2.5, dash='dash'),
            name='Normal Line',
            hovertemplate='Theoretical: %{x:.3f}<br>Expected: %{y:.0f}<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Q-Q Plot (Normality Test)', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Theoretical Quantiles', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Sample Quantiles', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=450,
            xaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True),
            legend=dict(font=dict(color=colors['text']), x=0.02, y=0.98),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['stat_qq'] = fig.to_json()
        
        # 6.3 Density Distribution
        fig = go.Figure()
        fig.add_trace(go.Histogram(
            x=prices,
            nbinsx=15,
            name='Price Distribution',
            marker_color=colors['primary'],
            marker_line_color='#1e293b' if mode == 'dark' else '#cbd5e1',
            marker_line_width=0.8,
            opacity=0.7,
            histnorm='probability density',
            hovertemplate='Price: $%{x}<br>Density: %{y:.3f}<extra></extra>'
        ))
        fig.update_layout(
            title=dict(text='Price Density Distribution', font=dict(size=16, color=colors['primary'], weight='bold'), x=0.5),
            xaxis_title=dict(text='Price ($)', font=dict(color=colors['text'])),
            yaxis_title=dict(text='Density', font=dict(color=colors['text'])),
            plot_bgcolor=colors['plot_bg'],
            paper_bgcolor=colors['paper_bg'],
            font=dict(color=colors['text']),
            height=420,
            xaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True, dtick=250),
            yaxis=dict(gridcolor=colors['grid'], tickfont=dict(color=colors['text']), linecolor=colors['grid'], linewidth=1, showgrid=True),
            margin=dict(l=60, r=40, t=60, b=60)
        )
        charts[mode]['stat_density'] = fig.to_json()
    
    print("Generated all 18 interactive charts with Plotly (Light & Dark modes)!")
    return charts