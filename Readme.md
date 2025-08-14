# Customer Behavior Analysis - Olist

This project analyzes customer behavior using the Olist e-commerce dataset.

## 📁 Project Structure

<pre>
<code>
Customer_behavior_analysis_olist/
├── README.md
├── load_to_mysql.py
├── notebooks/
│             └── sql_queries.ipynb
├── data/
│           └── raw/
│                       ├──olist_customers_dataset.csv
│                       ├── olist_geolocation_dataset.csv
│                       ├── olist_order_items_dataset.csv
│                       ├──olist_order_payments_dataset.csv
│                       ├── olist_order_reviews_dataset.csv
│                       ├──olist_orders_dataset.csv
│                       ├──olist_products_dataset.csv
│                       ├── olist_sellers_dataset.csv
│                       └── product_category_name_translation.csv  
├── outputs/
│               └── figures/
└──.gitignore
</code>
</pre>

## 📦 Environment Setup

This project uses **Python 3.10+** and is managed with **Miniconda** for dependency isolation.

.env File

The project requires a .env file in the root directory to store sensitive information (e.g., database credentials).
This file is listed in .gitignore, so it will not be uploaded to GitHub.

USER=your_username
PASSWORD=your_password
HOST=localhost
PORT=3306
DATABASE=your_db

Important:
Replace your_username, your_password, and your_db with your own credentials.



Note: Due to file size limitations, `olist_geolocation_dataset.csv` is not included in this repository.
To run the notebooks successfully, please manually download this file and place it inside the `raw_data/` folder.