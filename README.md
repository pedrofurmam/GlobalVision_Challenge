# GlobalVision - Support Case Analysis

**Candidate:** Pedro Furmam  
**Challenge:** GlobalVision Support Case Data Analysis

---

## 📋 Overview

This project provides a comprehensive analysis of GlobalVision's support case data. The main focus is on the **Jupyter Notebook** that performs data exploration, SQL-based processing, and visualization of key business metrics. Additionally, an interactive **Streamlit Dashboard** is included for real-time data exploration.

---

## 📁 Project Structure

```
GlobalVision_Challenge/
├── requirements.tx 
├── README.md
├── .venv/
├── dashboard/
│   ├──app.py 
|   └──final_support_cases_dataset.csv   #generatedbynoteboo
|                                                      
├── data/
│   ├── accounts_anonymized.json             
│   └── support_cases_anonymized.json        
|
└── notebooks/
    └── data_analysis.ipynb                  
```

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone or download this repository**

2. **Navigate to the project directory**
   ```bash
   cd GlobalVision_Challenge
   ```

3. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

4. **Activate the virtual environment**
   
   **Windows (PowerShell):**
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
   
   **Windows (Command Prompt):**
   ```cmd
   .venv\Scripts\activate.bat
   ```
   
   **Linux/Mac:**
   ```bash
   source .venv/bin/activate
   ```

5. **Install required libraries**
   ```bash
   pip install pandas jupyter seaborn matplotlib streamlit
   ```

---

## 📊 Using the Notebook

### Required Libraries

The notebook requires the following Python libraries:
- **pandas** - Data manipulation and analysis
- **sqlite3** - SQL database operations (included in Python standard library)
- **seaborn** - Statistical data visualization
- **matplotlib** - Plotting and visualization
- **jupyter** - Jupyter Notebook environment

### Running the Notebook

1. **Ensure your virtual environment is activated** (see step 4 above)

2. **Launch Jupyter Notebook**
   ```bash
   jupyter notebook
   ```

3. **Navigate to the notebook**
   - Open your browser to the Jupyter interface
   - Navigate to `notebooks/data_analysis.ipynb`

4. **Run all cells**
   - Click `Cell` → `Run All` or run cells individually

### Notebook Structure

The notebook is organized into four main parts:

#### **Part 1: Data Exploration**
- Load raw JSON datasets
- Explore data structure and content
- Identify data types, missing values, and duplicates
- Analyze unique values and categorical distributions

#### **Part 2: Data Processing**
- Create in-memory SQLite database
- Join accounts and support cases datasets using SQL
- Calculate business metrics:
  - Case duration (`days_active`)
  - Resolution time categories (`Immediate`, `Fast`, `Medium`, `Slow`, `Still Open`)
  - Time risk flags
  - Time from account creation to first case
- Clean and standardize data
- Export processed dataset to CSV

#### **Part 3: Data Visualization**
- Monthly case volume trends
- Resolution time distribution
- Case category breakdown
- Top 10 case types
- Time risk cases by priority
- Top 10 products
- Product vs Case Type heatmap
- Top 10 accounts with most cases

#### **Part 4: Business Insights**
- Key findings and patterns
- Actionable recommendations

### Important Notes

- The notebook must be run sequentially from top to bottom
- **The last cell exports the processed dataset** (`final_support_cases_dataset.csv`) which is required for the dashboard
- If you encounter any errors, ensure all libraries are installed correctly

---

## 🎨 Streamlit Dashboard

An interactive web dashboard is available for exploring the processed data visually.

### Running the Dashboard

1. **Ensure the notebook has been run completely** (to generate `final_support_cases_dataset.csv`)

2. **Activate your virtual environment** (if not already active)

3. **Navigate to the dashboard directory**
   ```bash
   cd dashboard
   ```

4. **Run the Streamlit app**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser** to the provided URL (typically `http://localhost:8501`)

### Dashboard Features

- **Interactive Filters**: Filter data by time period
- **KPIs**: Total cases, backlog, and SLA risk metrics
- **Visualizations**: 
  - Monthly case trends
  - Resolution time distribution
  - Top case types and products
  - Time risk analysis
  - Product-type correlation heatmap
  - Top accounts analysis
- **Business Insights**: Key findings and recommendations

---

## 📈 Key Metrics and KPIs

The analysis focuses on several important business metrics:

1. **Case Volume**: Total number of support cases over time
2. **Resolution Time**: Categorization of cases by resolution speed
3. **Time Risk**: Cases at risk of breaching service level agreements
4. **Backlog**: Currently open cases requiring attention
5. **Product Performance**: Distribution of cases by product
6. **Account Analysis**: Accounts generating the most support requests
7. **Case Types**: Most common types of support issues

---

## 🔍 Main Insights

- **~30% of cases** are License Activation issues for GVD product
- **35 Urgent cases** have breached Time risk
- **1,186 Normal cases** in backlog
- **35% of cases** are classified as "Undefined" or "Other"
- Significant opportunities for automation and self-service

---



## 👤 **Pedro Furmam**  

