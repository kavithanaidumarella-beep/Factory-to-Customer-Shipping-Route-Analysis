# Nassau Candy Shipping Route Efficiency Analysis

## Project Overview

The **Nassau Candy Shipping Route Efficiency Analysis** project focuses on analyzing factory-to-customer shipping operations using Python and data analytics techniques.

The main objective is to understand shipping performance, compare delivery lead times across different shipping modes and factories, identify slow shipping routes, and analyze monthly order trends.

This project uses the Nassau Candy Distributor dataset to generate meaningful insights that can help improve shipping efficiency and support better logistics decisions.

## Objectives

- Analyze shipping performance across different shipping modes.
- Compare average delivery lead times among factories.
- Identify the top 10 slowest factory-to-state shipping routes.
- Analyze monthly order trends.
- Generate insights to support logistics and distribution planning.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib

## Dataset Description

The dataset contains information about customer orders, products, shipping details, sales, and factory-related information.

Important columns include:

- Order ID
- Order Date
- Ship Date
- Ship Mode
- Customer ID
- City
- State/Province
- Region
- Product Name
- Sales
- Units
- Gross Profit
- Cost

## Data Processing

The following data processing steps were performed:

1. Loaded the dataset using Pandas.
2. Checked missing values and duplicate records.
3. Converted order and shipping dates into datetime format.
4. Mapped products to their respective factories.
5. Calculated shipping lead time using order date and ship date.
6. Created factory-to-state route information.
7. Prepared the processed dataset for visualization.

## Data Visualization

The project includes one dashboard containing four important visualizations:

### 1. Average Lead Time by Ship Mode
Compares average shipping lead time across different shipping modes.

### 2. Average Lead Time by Factory
Analyzes and compares shipping lead times across different factories.

### 3. Top 10 Slowest Factory-to-State Routes
Identifies routes with the highest average shipping lead times.

### 4. Monthly Order Trends
Shows how the number of unique customer orders changes over time.





## Key Outcomes

- Evaluated average shipping lead times.
- Compared shipping performance across factories.
- Identified potentially slow factory-to-state routes.
- Examined monthly order patterns.
- Presented findings through a compact analytical dashboard.


## Conclusion

This project demonstrates how Python-based data analytics can be used to examine shipping operations and identify areas that may require improvement. The visualizations provide a clear overview of factory performance, shipping lead times, route efficiency, and order trends.



## Acknowledgement

This project was developed for learning and practical application of Python programming, data analysis, data preprocessing, and data visualization.
