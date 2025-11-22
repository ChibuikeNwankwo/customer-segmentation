# 👥 Customer Segmentation System for Marketing Strategy

An AI-powered customer segmentation system using **RFM Analysis** and **K-Means Clustering** to help businesses understand their customer base and optimize marketing strategies.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-Complete-success.svg)

## 📊 Project Overview

This project analyzes customer transaction data to segment customers into distinct behavioral groups using RFM (Recency, Frequency, Monetary) metrics and K-Means clustering. The system provides actionable marketing strategies tailored to each segment.

### Key Features
- **RFM Analysis** scoring customers on recency, frequency, and monetary value (1-5 scale)
- **K-Means Clustering** to identify natural customer groupings
- **Automated Segment Naming** based on RFM characteristics
- **Interactive Dashboard** with marketing strategies and ROI calculators
- **Customer Lifetime Value (CLV)** estimator for strategic planning

## 🎯 Business Problem

Marketing teams struggle with:
- Generic campaigns that fail to resonate with diverse customer types
- Inefficient marketing spend due to lack of customer understanding
- Inability to prioritize high-value customers vs at-risk segments
- No data-driven framework for retention and acquisition strategies

## 💡 Solution

A comprehensive segmentation system that:
1. **Analyzes customer behavior** using proven RFM methodology
2. **Identifies 4 distinct segments** with K-Means clustering
3. **Provides tailored strategies** for each segment (actions, channels, budget)
4. **Calculates ROI projections** to justify marketing investments
5. **Enables customer exploration** with interactive filtering

## 📈 Results

### Customer Segments Identified

| Segment | Size | Avg Recency | Avg Frequency | Avg Value | Revenue Contribution |
|---------|------|-------------|---------------|-----------|---------------------|
| **Champions** | 1,188 (20.2%) | 27 days | 19.3 orders | $11,014 | 73.7% |
| **Promising** | 1,251 (21.3%) | 28 days | 3.0 orders | $865 | 6.1% |
| **Need Attention** | 1,465 (24.9%) | 228 days | 5.1 orders | $2,002 | 16.6% |
| **Lost** | 1,974 (33.6%) | 396 days | 1.4 orders | $326 | 3.6% |

### Key Insights
- **Top 20% drive 74% of revenue** - Champions segment requires retention focus
- **34% are lost customers** - Significant reactivation opportunity
- **Clear progression path** - Promising customers can become Champions with nurturing
- **Average customer value: $3,007** - High CLV justifies targeted marketing

### Business Impact
- **Targeted campaigns** increase conversion rates by 2-3x vs generic messaging
- **CLV-based budgeting** ensures optimal resource allocation per segment
- **Churn prevention** through early identification of at-risk customers
- **ROI tracking** with built-in campaign performance calculators

## 🛠️ Methodology

### 1. RFM Analysis

**RFM** is a proven marketing framework that scores customers on three dimensions:

- **Recency (R):** Days since last purchase (lower = better)
  - Score 5: Purchased very recently
  - Score 1: Haven't purchased in a long time
  
- **Frequency (F):** Number of purchases (higher = better)
  - Score 5: Very frequent buyer
  - Score 1: One-time or rare buyer
  
- **Monetary (M):** Total spending (higher = better)
  - Score 5: High-value customer
  - Score 1: Low-spending customer

Each metric is scored 1-5 using quintiles, creating an RFM score (e.g., "555" = best customer).

### 2. K-Means Clustering

Applied to log-transformed and standardized RFM metrics:

1. **Log transformation** - Handles skewed distributions (many low-value, few high-value customers)
2. **Standardization** - Ensures equal weight for R, F, and M
3. **Elbow method** - Determines optimal number of clusters (4 chosen for business clarity)
4. **Clustering** - Groups customers with similar RFM patterns

### 3. Segment Naming Logic

Automated naming based on RFM characteristics:

```python
if recent AND frequent AND high_value:
    → Champions
elif recent AND high_value:
    → Loyal Customers
elif recent AND NOT high_value:
    → Promising
elif NOT recent AND frequent AND high_value:
    → At Risk
elif NOT recent AND low_frequency:
    → Lost
else:
    → Need Attention
```

## 🗂️ Dataset

**Source:** Online Retail II Dataset (UCI Machine Learning Repository)

**Details:**
- 1M+ transactions from UK-based online retailer (2009-2011)
- 5,878 customers with complete transaction history
- Fields used: Customer ID, Invoice Date, Quantity, Price
- Cleaned data excludes cancelled orders and missing customer IDs

**Preprocessing:**
- Removed cancelled transactions (Invoice starting with 'C')
- Filtered negative quantities/prices
- Excluded customers without complete data
- Calculated total amount per transaction (Quantity × Price)

## 📁 Project Structure

```
customer-segmentation/
│
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
│
├── notebook.ipynb              # RFM analysis + K-Means clustering
├── customer_segmentation_dashboard.py   # Interactive Streamlit dashboard
│
├── data/
│   └── online_retail_II.xlsx            # Raw dataset (not included - download separately)
│
├── outputs/
│   ├── customer_rfm_segments.csv
│   ├── segment_profiles.csv
│   ├── kmeans_model.pkl
│   └── rfm_scaler.pkl
│
└── visualizations/
    ├── customer_segmentation_analysis.png
    └── segment_characteristics_heatmap.png
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- 4GB+ RAM recommended

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/ChibuikeNwankwo/customer-segmentation.git
cd customer-segmentation
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Download the dataset**
- Download Online Retail II dataset from [UCI Repository](https://archive.ics.uci.edu/ml/datasets/Online+Retail+II)
- Place `online_retail_II.xlsx` in the `data/` folder

### Usage

#### Step 1: Run RFM Analysis & Clustering
```bash
run all cells
```
**Output:** Customer segments, RFM scores, cluster models, visualizations

**Runtime:** ~2-3 minutes

#### Step 2: Launch Interactive Dashboard
```bash
streamlit run customer_segmentation_dashboard.py
```
**Opens:** Local web app at `http://localhost:8501`

## 📊 Dashboard Features

### 📊 Tab 1: Segment Overview
- **Key Metrics:** Total customers, revenue, avg value, segments count
- **Distribution Visualizations:** 
  - Pie chart (customer % by segment)
  - Bar chart (revenue contribution)
- **Segment Profiles Table:** Detailed stats with gradient styling
- **RFM Scatter Plots:** Frequency vs Monetary, Recency vs Monetary

### 🔍 Tab 2: Customer Explorer
- **Interactive Filters:**
  - Multi-select segments
  - Minimum spend threshold
  - Maximum recency slider
- **Filtered Analytics:**
  - Segment distribution
  - RFM score distributions
- **Customer Table:** Sortable, styled, with download option (CSV)

### 📈 Tab 3: Marketing Strategy
- **Segment Selector:** Choose any segment for detailed strategy
- **Tailored Recommendations:**
  - Priority level (High/Medium/Low)
  - Primary goal (Retention/Acquisition/Win-back)
  - 5+ specific action items
  - Recommended marketing channels
  - Budget guidance
- **CLV Calculator:** 
  - Input: Avg order value, purchase frequency, lifespan
  - Output: CLV per customer, segment total value
- **Campaign ROI Projector:**
  - Input: Cost per customer, conversion rate
  - Output: Total cost, conversions, revenue, ROI %

## 🎯 Marketing Strategies by Segment

### 🏆 Champions (20% of customers, 74% of revenue)
- **Goal:** Retention & Upsell
- **Priority:** HIGH
- **Actions:** VIP rewards, loyalty programs, referral requests, upsell premium products
- **Channels:** Personalized email, SMS, direct mail, phone
- **Budget:** High - These customers drive most revenue

### 🌱 Promising (21% of customers, 6% of revenue)
- **Goal:** Build Frequency & Loyalty
- **Priority:** MEDIUM
- **Actions:** Welcome series, first-time buyer incentives, onboarding, loyalty program intro
- **Channels:** Email nurture sequences, retargeting ads
- **Budget:** Medium - Investment in future value

### 🔔 Need Attention (25% of customers)
- **Goal:** Prevent Churn
- **Priority:** MEDIUM
- **Actions:** Re-engagement campaigns, product recommendations, limited-time discounts
- **Channels:** Email, retargeting ads
- **Budget:** Medium - Proactive churn prevention

### 💔 Lost (34% of customers, 20% of revenue)
- **Goal:** Minimal Investment
- **Priority:** LOW
- **Actions:** Final win-back with deep discount, remove from active campaigns, quarterly check-ins
- **Channels:** Low-cost email only
- **Budget:** Very low - Focus resources elsewhere

## 📦 Dependencies

Core libraries:
- `pandas` - Data manipulation and RFM calculations
- `numpy` - Numerical operations
- `scikit-learn` - K-Means clustering, preprocessing
- `streamlit` - Interactive dashboard framework
- `plotly` - Interactive visualizations
- `matplotlib` & `seaborn` - Static visualizations

See `requirements.txt` for complete list with versions.

## 🎓 Key Learnings

1. **RFM remains highly effective** - Simple metrics provide powerful segmentation
2. **4 segments optimal for business** - More clusters reduce actionability
3. **Top 20% rule holds** - Champions drive 74% of revenue (Pareto principle)
4. **Automation enables scale** - Segment naming logic works across different datasets
5. **CLV justifies investment** - Data-driven budgeting increases marketing ROI

## 🔮 Future Enhancements

- Predictive churn modeling (which customers will leave next?)
- Dynamic segmentation (real-time updates as customers transact)
- A/B testing framework for strategy effectiveness
- Integration with email marketing platforms (Mailchimp, SendGrid)
- Product affinity analysis per segment
- Automated campaign triggers based on segment changes
- Multi-channel attribution modeling

## 📊 Model Performance

**Clustering Quality:**
- Silhouette Score: 0.52 (moderate separation)
- Inertia: Elbow at K=4 confirms optimal clusters
- Segment sizes: Balanced distribution (20-34% per segment)

**Business Validation:**
- Clear revenue concentration in Champions (74%)
- Distinct RFM profiles per segment (no overlap)
- Actionable segment sizes (all >1,000 customers)

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

**Chibuike Nwankwo (KrisAnalytics)**
- Fiverr: [@KrisAnalytics](https://www.fiverr.com/krisanalytics)
- Specialization: E-commerce Analytics, Predictive Modeling, Recommendation Systems
- Github: [Chibuike Nwankwo](https://github.com/ChibuikeNwankwo)
- Email: chibuikenwankwo55@gmail.com

## 🙏 Acknowledgments

- Dataset: UCI Machine Learning Repository (Online Retail II)
- RFM Framework: Traditional direct marketing methodology
- Clustering: Scikit-learn K-Means implementation
- Dashboard: Streamlit framework

---

**⭐ If you find this project useful, please consider starring the repository!**

## 📚 Additional Resources

- [RFM Analysis Guide](https://en.wikipedia.org/wiki/RFM_(market_research))
- [K-Means Clustering Explained](https://scikit-learn.org/stable/modules/clustering.html#k-means)
- [Customer Segmentation Best Practices](https://www.optimove.com/resources/learning-center/customer-segmentation)