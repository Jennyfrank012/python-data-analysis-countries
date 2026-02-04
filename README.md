 ## Python Data Analysis – Countries Dataset

This project analyzes a publicly available dataset containing country population and GDP per capita data using Python’s Pandas library.

The goal is to explore the dataset, calculate summary statistics, and examine relationships between numerical features.


## 📁 Project Structure

```
├── panda-GDPcal.py
├── CountriesSD.csv
└── README.md
```


## 📊 Dataset Description

The dataset contains information on:

* Country name
* Country code
* Population
* GDP per Capita

Some values contain missing data (NaN), which is common in real-world datasets.


## ✅ Tasks Completed

### 1. Data Exploration

* Displayed the first few rows using `head()`
* Checked data types using `info()`
* Generated summary statistics using `describe()`

### 2. Statistical Analysis

* Calculated:

  * Mean
  * Median
  * Mode
  * Standard Deviation
* Computed correlation between numerical features using `corr()`


## 🛠 Technologies Used

* Python 3
* Pandas


## ▶ How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/your-username/python-data-analysis-countries.git
```

2. Navigate to the project folder:

```bash
cd python-data-analysis-countries
```

3. Install required package:

```bash
pip install pandas
```

4. Run the analysis script:

```bash
python analysis.py
```


## 📈 Key Insights

* Population sizes vary significantly across countries
* GDP per capita shows large variation
* There is little to no correlation between population and GDP per capita

## 🚀 Future Improvements

* Handle missing values properly
* Add data visualizations
* Perform deeper statistical analysis


## 👤 Author

Jennifer Nwegwu
