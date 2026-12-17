# Retail Data Analytics Spark Project

# Introduction
London Gift Shop (LGS) is a UK-based online retailer specializing in giftware. As the business seeks to improve operational efficiency and make more informed decisions, it aims to establish a company-wide data analytics strategy by consolidating data from different business systems into a centralized analytics environment.

The goal is to establish a scalable data foundation that supports data integration across different business functions, enables more efficient large-scale data processing, and provides reliable datasets for business intelligence and data-driven decision-making across the organization.

# Databricks Implementation
The analysis provides actionable insights into customer purchasing behavior, sales performance, and customer retention. By examining invoice value distribution, order trends, monthly sales growth, active users, and customer acquisition patterns, LGS can identify revenue opportunities and potential business challenges. Combined with RFM segmentation, these insights enable LGS to identify champions and at-risk customers, develop targeted marketing campaigns, encourage repeat purchases, increase average order value, and ultimately support sustainable revenue growth. See below scripts for details.

[LGS Retail Data Analytics Spark Project Results](./notebook/Retail%20Data%20Analytics%20with%20PySpark.ipynb)

In this project, Databricks and PySpark are used to build a scalable data processing and analytics workflow. Data is extracted from a PostgreSQL database using ```\copy retail FROM 'retail.csv' WITH (FORMAT csv, HEADER true)``` and loaded into Databricks using Unity Catalog 'Create or modify a table' option, where PySpark is used to process, transform, and organize datasets for downstream analytics.

![Diagram with data ingestion](./assets/architecture.svg)

# Future Improvement
- **Medallion Architecture**: Implement a Bronze, Silver, and Gold data architecture using Delta Lake to organize raw, cleaned, and analytics-ready data, improving data quality, maintainability, and scalability.

- **Incremental Data Ingestion**: Implement incremental data loading from PostgreSQL to Databricks to avoid repeatedly processing the entire dataset and improve pipeline efficiency.

- **Delta Lake Optimization**: Leverage Delta Lake features such as ACID transactions, schema enforcement, MERGE INTO, and time travel to improve data reliability, consistency, and maintainability.