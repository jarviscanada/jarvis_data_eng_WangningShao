# Introduction
London Gift Shop (LGS) is a UK-based online retailer specializing in giftware. Despite operating for several years, the business has experienced stagnant revenue growth. To better understand customer purchasing behavior and identify opportunities for growth, the marketing team aims to analyze two years of historical transaction data and develop more effective sales and marketing strategies.

Using **VS Code and Python**, I leveraged **Pandas and NumPy** for data processing and manipulation, and **Matplotlib** for data visualization. I performed exploratory data analysis (EDA) to uncover purchasing patterns and customer trends, working with the transaction data through data analytics and data warehousing concepts. Based on these findings, I developed an **RFM (Recency, Frequency, Monetary) segmentation model** to categorize customers according to their purchasing behavior and value to the business.

The resulting customer segments can help LGS identify its most valuable customers, better understand different customer groups, and design targeted marketing campaigns to improve customer retention, encourage repeat purchases, and support revenue growth.

# Prerequisites
1. Obtain data from below link and insert them into database
```
wget https://raw.githubusercontent.com/jarviscanada/jarvis_data_eng_demo/feature/data/python_data_wrangling/psql/retail.sql

# start your db instance then run the following
# to load retail data to psql instance 
psql -h hostname -p portnumber -U username databasename -f retail.sql
```
2. Obtain data from below link and put it under data folder
```
wget https://raw.githubusercontent.com/jarviscanada/jarvis_data_eng_demo/feature/data/python_data_wrangling/data/online_retail_II.csv
```
3. Install dependencies
```
python -m pip install -r requirements.txt
```

# Implementaion
## Project Architecture
![Retail Data Architecture](./assets/architecture.svg)

## Data Analytics and Wrangling
The analysis provides actionable insights into customer purchasing behavior, sales performance, and customer retention. By examining invoice value distribution, order trends, monthly sales growth, active users, and customer acquisition patterns, LGS can identify revenue opportunities and potential business challenges. Combined with RFM segmentation, these insights enable LGS to identify champions and at-risk customers, develop targeted marketing campaigns, encourage repeat purchases, increase average order value, and ultimately support sustainable revenue growth. See below scripts for details.

[LGS Data Analytics Results](./python_data_wrangling/retail_data_analytics_wrangling.ipynb)

# Improvements
- **Additional Business KPIs**: Incorporate additional metrics, such as Average Order Value to gain deeper insights into customer purchasing behavior and business performance.

- **Improve Customer Analysis**: Analyze customer retention and repeat purchase patterns over time to identify opportunities to improve customer loyalty and lifetime value.

- **Enhance RFM Analysis**: Evaluate the revenue contribution of each RFM segment to better understand which customer groups generate the most value and prioritize marketing efforts accordingly.