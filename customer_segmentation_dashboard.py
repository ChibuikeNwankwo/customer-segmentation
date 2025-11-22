import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page config
st.set_page_config(page_title="Customer Segmentation Dashboard", layout="wide")

# Load data
@st.cache_data
def load_data():
    rfm = pd.read_csv('customer_rfm_segments.csv')
    segment_profiles = pd.read_csv('segment_profiles.csv', index_col=0)
    return rfm, segment_profiles

rfm, segment_profiles = load_data()

# Title and description
st.title("👥 Customer Segmentation Dashboard")
st.markdown("**AI-powered customer segmentation using RFM Analysis + K-Means Clustering**")

# Sidebar for navigation
tab = st.sidebar.radio("Navigation", 
                       ["📊 Segment Overview", 
                        "🔍 Customer Explorer", 
                        "📈 Marketing Strategy"])

# Segment color mapping
segment_colors = {
    'Champions': '#2ecc71',
    'Loyal Customers': '#3498db',
    'Promising': '#f39c12',
    'At Risk': '#e74c3c',
    'Need Attention': '#9b59b6',
    'Hibernating': '#95a5a6',
    'Lost': '#34495e',
    'About to Sleep': '#e67e22'
}

# TAB 1: SEGMENT OVERVIEW
if tab == "📊 Segment Overview":
    st.header("📊 Customer Segment Overview")
    st.markdown("Understand your customer base and segment characteristics")
    
    # Key metrics
    total_customers = len(rfm)
    total_revenue = rfm['Monetary'].sum()
    avg_customer_value = rfm['Monetary'].mean()
    segments_count = rfm['Segment'].nunique()
    
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Customers", f"{total_customers:,}")
    col2.metric("Total Revenue", f"${total_revenue:,.0f}")
    col3.metric("Avg Customer Value", f"${avg_customer_value:,.0f}")
    col4.metric("Segments Identified", segments_count)
    
    st.markdown("---")
    
    # Segment distribution
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Customer Distribution by Segment")
        
        segment_counts = rfm['Segment'].value_counts()
        
        fig = px.pie(
            values=segment_counts.values,
            names=segment_counts.index,
            color=segment_counts.index,
            color_discrete_map=segment_colors,
            hole=0.4
        )
        fig.update_traces(textposition='inside', textinfo='percent+label')
        fig.update_layout(
            showlegend=True,
            height=400
        )
        st.plotly_chart(fig, width='stretch')
        
    with col2:
        st.subheader("Revenue Contribution by Segment")
        
        segment_revenue = rfm.groupby('Segment')['Monetary'].sum().sort_values(ascending=True)
        
        fig = go.Figure()
        
        for segment in segment_revenue.index:
            fig.add_trace(go.Bar(
                y=[segment],
                x=[segment_revenue[segment]],
                orientation='h',
                name=segment,
                marker_color=segment_colors.get(segment, '#95a5a6'),
                text=f"${segment_revenue[segment]:,.0f}",
                textposition='outside',
                showlegend=False
            ))
        
        fig.update_layout(
            height=400,
            xaxis_title="Total Revenue ($)",
            yaxis_title="",
            margin=dict(l=150)
        )
        
        st.plotly_chart(fig, width='stretch')
    
    st.markdown("---")
    
    # Segment characteristics
    st.subheader("📋 Segment Profiles")
    
    segment_table = rfm.groupby('Segment').agg({
        'CustomerID': 'count',
        'Recency': 'mean',
        'Frequency': 'mean',
        'Monetary': 'mean'
    }).round(2)
    
    segment_table['Percentage'] = (segment_table['CustomerID'] / total_customers * 100).round(1)
    segment_table['Revenue_Contribution'] = (rfm.groupby('Segment')['Monetary'].sum() / total_revenue * 100).round(1)
    
    segment_table = segment_table.rename(columns={
        'CustomerID': 'Customer Count',
        'Recency': 'Avg Recency (days)',
        'Frequency': 'Avg Frequency',
        'Monetary': 'Avg Value ($)',
        'Percentage': 'Customer %',
        'Revenue_Contribution': 'Revenue %'
    })
    
    segment_table = segment_table.sort_values('Avg Value ($)', ascending=False)
    
    st.dataframe(
        segment_table.style.background_gradient(subset=['Avg Value ($)'], cmap='Greens')
                          .background_gradient(subset=['Revenue %'], cmap='Blues')
                          .format({
                              'Avg Recency (days)': '{:.0f}',
                              'Avg Frequency': '{:.1f}',
                              'Avg Value ($)': '${:,.0f}',
                              'Customer %': '{:.1f}%',
                              'Revenue %': '{:.1f}%'
                          }),
        width='stretch'
    )
    
    st.markdown("---")
    
    # RFM scatter plots
    st.subheader("🎯 RFM Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fig = px.scatter(
            rfm,
            x='Frequency',
            y='Monetary',
            color='Segment',
            color_discrete_map=segment_colors,
            hover_data=['CustomerID', 'Recency'],
            title='Frequency vs Monetary Value',
            opacity=0.7
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, width='stretch')
    
    with col2:
        fig = px.scatter(
            rfm,
            x='Recency',
            y='Monetary',
            color='Segment',
            color_discrete_map=segment_colors,
            hover_data=['CustomerID', 'Frequency'],
            title='Recency vs Monetary Value',
            opacity=0.7
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, width='stretch')

# TAB 2: CUSTOMER EXPLORER
elif tab == "🔍 Customer Explorer":
    st.header("🔍 Customer Explorer")
    st.markdown("Filter and explore individual customers by segment")
    
    # Filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        selected_segments = st.multiselect(
            "Select Segments",
            options=rfm['Segment'].unique().tolist(),
            default=rfm['Segment'].unique().tolist()
        )
    
    with col2:
        min_monetary = st.number_input(
            "Minimum Spend ($)",
            min_value=0.0,
            max_value=float(rfm['Monetary'].max()),
            value=0.0,
            step=100.0
        )
    
    with col3:
        max_recency = st.slider(
            "Max Recency (days)",
            min_value=0,
            max_value=int(rfm['Recency'].max()),
            value=int(rfm['Recency'].max()),
            step=10
        )
    
    # Apply filters
    filtered_rfm = rfm[
        (rfm['Segment'].isin(selected_segments)) &
        (rfm['Monetary'] >= min_monetary) &
        (rfm['Recency'] <= max_recency)
    ]
    
    st.markdown(f"**{len(filtered_rfm):,} customers match your filters**")
    
    # Summary metrics for filtered customers
    if len(filtered_rfm) > 0:
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Filtered Customers", f"{len(filtered_rfm):,}")
        col2.metric("Avg Recency", f"{filtered_rfm['Recency'].mean():.0f} days")
        col3.metric("Avg Frequency", f"{filtered_rfm['Frequency'].mean():.1f}")
        col4.metric("Total Value", f"${filtered_rfm['Monetary'].sum():,.0f}")
        
        st.markdown("---")
        
        # Visualizations
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Segment Distribution (Filtered)")
            
            filtered_segments = filtered_rfm['Segment'].value_counts()
            
            fig = px.bar(
                x=filtered_segments.index,
                y=filtered_segments.values,
                color=filtered_segments.index,
                color_discrete_map=segment_colors,
                labels={'x': 'Segment', 'y': 'Customer Count'}
            )
            fig.update_layout(showlegend=False, height=350)
            st.plotly_chart(fig, width='stretch')
        
        with col2:
            st.subheader("RFM Score Distribution")
            
            score_dist = filtered_rfm[['R_Score', 'F_Score', 'M_Score']].melt(
                var_name='Metric', value_name='Score'
            )
            
            fig = px.box(
                score_dist,
                x='Metric',
                y='Score',
                color='Metric',
                labels={'Metric': 'RFM Component', 'Score': 'Score (1-5)'}
            )
            fig.update_layout(showlegend=False, height=350)
            st.plotly_chart(fig, width='stretch')
        
        st.markdown("---")
        
        # Customer table
        st.subheader("📋 Customer Details")
        
        display_cols = ['CustomerID', 'Segment', 'Recency', 'Frequency', 'Monetary', 
                       'R_Score', 'F_Score', 'M_Score', 'RFM_Score']
        
        display_rfm = filtered_rfm[display_cols].sort_values('Monetary', ascending=False)
        
        st.dataframe(
            display_rfm.style.background_gradient(subset=['Monetary'], cmap='Greens')
                             .background_gradient(subset=['Frequency'], cmap='Blues')
                             .format({
                                 'Recency': '{:.0f}',
                                 'Frequency': '{:.0f}',
                                 'Monetary': '${:,.2f}'
                             }),
            width='stretch',
            height=400
        )
        
        # Download button
        csv = display_rfm.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Customers (CSV)",
            data=csv,
            file_name="filtered_customers.csv",
            mime="text/csv"
        )
    else:
        st.warning("⚠️ No customers match your filter criteria. Try adjusting the filters.")

# TAB 3: MARKETING STRATEGY
elif tab == "📈 Marketing Strategy":
    st.header("📈 Marketing Strategy Recommendations")
    st.markdown("Actionable strategies for each customer segment")
    
    # Segment selector
    selected_segment = st.selectbox(
        "Select Segment for Strategy",
        options=sorted(rfm['Segment'].unique())
    )
    
    segment_data = rfm[rfm['Segment'] == selected_segment]
    
    # Segment metrics
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Customers", f"{len(segment_data):,}")
    col2.metric("Avg Recency", f"{segment_data['Recency'].mean():.0f} days")
    col3.metric("Avg Frequency", f"{segment_data['Frequency'].mean():.1f}")
    col4.metric("Avg Value", f"${segment_data['Monetary'].mean():,.0f}")
    
    st.markdown("---")
    
    # Strategy recommendations based on segment
    strategies = {
        'Champions': {
            'icon': '🏆',
            'priority': 'HIGH',
            'goal': 'Retention & Upsell',
            'actions': [
                'Reward with exclusive VIP programs and early access to new products',
                'Implement loyalty points system with premium tier benefits',
                'Request reviews and referrals (they are your best advocates)',
                'Send personalized thank-you messages and special offers',
                'Upsell premium products and complementary items'
            ],
            'channels': ['Email (personalized)', 'SMS', 'Direct Mail', 'Phone Call'],
            'budget': 'High - These customers drive most revenue'
        },
        'Loyal Customers': {
            'icon': '💎',
            'priority': 'HIGH',
            'goal': 'Increase Purchase Frequency',
            'actions': [
                'Encourage more frequent purchases with time-limited offers',
                'Create subscription or auto-replenishment programs',
                'Cross-sell related products based on purchase history',
                'Invite to exclusive events or webinars',
                'Offer bundle deals to increase basket size'
            ],
            'channels': ['Email', 'SMS', 'Push Notifications'],
            'budget': 'Medium-High - Strong ROI potential'
        },
        'Promising': {
            'icon': '🌱',
            'priority': 'MEDIUM',
            'goal': 'Build Frequency & Loyalty',
            'actions': [
                'Welcome series with educational content about products',
                'First-time buyer incentives for second purchase',
                'Onboarding campaigns to build product engagement',
                'Survey to understand needs and preferences',
                'Introduce to loyalty program benefits'
            ],
            'channels': ['Email (nurture sequence)', 'Retargeting Ads'],
            'budget': 'Medium - Investment in future value'
        },
        'At Risk': {
            'icon': '⚠️',
            'priority': 'HIGH',
            'goal': 'Win-Back & Re-engagement',
            'actions': [
                'Personalized win-back campaigns with special discounts',
                'Survey to understand why they stopped buying',
                'Showcase new products or improvements since last purchase',
                'Limited-time "We miss you" offers',
                'Retargeting ads with high-value propositions'
            ],
            'channels': ['Email', 'Retargeting Ads', 'Direct Mail'],
            'budget': 'High - Prevent churn of high-value customers'
        },
        'Need Attention': {
            'icon': '🔔',
            'priority': 'MEDIUM',
            'goal': 'Prevent Churn',
            'actions': [
                'Re-engagement campaigns with incentives',
                'Product recommendations based on past purchases',
                'Limited-time discount offers to stimulate purchase',
                'Survey to identify barriers to purchase',
                'Showcase customer success stories'
            ],
            'channels': ['Email', 'Retargeting Ads'],
            'budget': 'Medium - Proactive churn prevention'
        },
        'Hibernating': {
            'icon': '😴',
            'priority': 'LOW-MEDIUM',
            'goal': 'Reactivation',
            'actions': [
                'Deep discount win-back campaigns',
                'Product updates and new feature announcements',
                'Customer feedback surveys with incentive',
                'Reminder of unused account balance or points',
                'Seasonal or holiday special offers'
            ],
            'channels': ['Email', 'Social Media Ads'],
            'budget': 'Low-Medium - Test reactivation potential'
        },
        'Lost': {
            'icon': '💔',
            'priority': 'LOW',
            'goal': 'Minimal Investment',
            'actions': [
                'Final win-back attempt with significant discount',
                'Remove from active campaigns to reduce costs',
                'Quarterly check-in with major announcements',
                'Survey to understand churn reasons (for insights)',
                'Archive from expensive marketing channels'
            ],
            'channels': ['Low-cost email only'],
            'budget': 'Very Low - Focus resources elsewhere'
        },
        'About to Sleep': {
            'icon': '⏰',
            'priority': 'MEDIUM',
            'goal': 'Urgent Re-engagement',
            'actions': [
                'Immediate intervention with compelling offer',
                'Personalized outreach highlighting missed value',
                'Create urgency with flash sales or limited inventory',
                'Retarget with best-selling products',
                'Consider phone outreach for high-value customers'
            ],
            'channels': ['Email', 'SMS', 'Retargeting Ads'],
            'budget': 'Medium - Time-sensitive intervention'
        }
    }
    
    if selected_segment in strategies:
        strategy = strategies[selected_segment]
        
        # Display strategy
        st.markdown(f"## {strategy['icon']} {selected_segment}")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Priority", strategy['priority'])
        col2.metric("Primary Goal", strategy['goal'])
        col3.metric("Budget Level", strategy['budget'])
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🎯 Recommended Actions")
            for i, action in enumerate(strategy['actions'], 1):
                st.markdown(f"{i}. {action}")
        
        with col2:
            st.subheader("📢 Marketing Channels")
            for channel in strategy['channels']:
                st.markdown(f"✅ {channel}")
        
        st.markdown("---")
        
        # CLV Calculator
        st.subheader("💰 Customer Lifetime Value (CLV) Estimator")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            avg_order_value = st.number_input(
                "Avg Order Value ($)",
                min_value=10.0,
                value=float(segment_data['Monetary'].mean() / segment_data['Frequency'].mean()),
                step=10.0
            )
        
        with col2:
            purchase_frequency = st.number_input(
                "Purchases per Year",
                min_value=0.5,
                value=float(segment_data['Frequency'].mean()),
                step=0.5
            )
        
        with col3:
            customer_lifespan = st.slider(
                "Customer Lifespan (years)",
                min_value=1,
                max_value=10,
                value=3
            )
        
        # Calculate CLV
        clv = avg_order_value * purchase_frequency * customer_lifespan
        segment_total_clv = clv * len(segment_data)
        
        st.markdown("---")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("CLV per Customer", f"${clv:,.0f}")
        col2.metric("Segment Total CLV", f"${segment_total_clv:,.0f}")
        col3.metric("Segment Size", f"{len(segment_data):,} customers")
        
        # ROI Projection
        st.markdown("---")
        st.subheader("📊 Campaign ROI Projection")
        
        col1, col2 = st.columns(2)
        
        with col1:
            campaign_cost_per_customer = st.number_input(
                "Campaign Cost per Customer ($)",
                min_value=1.0,
                max_value=100.0,
                value=10.0,
                step=1.0
            )
            
            conversion_rate = st.slider(
                "Expected Conversion Rate (%)",
                min_value=1.0,
                max_value=50.0,
                value=10.0,
                step=1.0
            ) / 100
        
        with col2:
            # Calculate ROI
            total_campaign_cost = campaign_cost_per_customer * len(segment_data)
            expected_conversions = len(segment_data) * conversion_rate
            expected_revenue = expected_conversions * avg_order_value
            expected_roi = ((expected_revenue - total_campaign_cost) / total_campaign_cost) * 100
            
            st.metric("Total Campaign Cost", f"${total_campaign_cost:,.0f}")
            st.metric("Expected Conversions", f"{expected_conversions:,.0f}")
            st.metric("Expected Revenue", f"${expected_revenue:,.0f}")
            
            if expected_roi > 0:
                st.success(f"**Projected ROI: {expected_roi:,.1f}%** ✅")
            else:
                st.error(f"**Projected ROI: {expected_roi:,.1f}%** ❌")
    
    else:
        st.info("Select a segment to view marketing strategy recommendations")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>Customer Segmentation Dashboard | RFM Analysis + K-Means Clustering</p>
    <p>Built with Streamlit, Scikit-learn, and Plotly</p>
</div>
""", unsafe_allow_html=True)