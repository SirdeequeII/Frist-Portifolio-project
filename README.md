Project Title:
Analysis of Crop Yield Fertilizer, and Farm Practices.

Project Description:
This project demonstrates a basic AgriTech data analysis workflow using simulated farm-level data.
The dataset represents 150 farms with information on crop type, farm area, fertilizer type, irrigation method, and yield per hectare.
The objective is to clean the data, analyze relationships between farming practices and yield, and visualize key patterns that can support data-driven agricultural decision-making.

Project Objectives:
The objectives of this project are to:
- Generate and organize farm-level agricultural data
- Clean and prepare the data for analysis
- Analyze the relationship between fertilizer type and crop yield
- Compare average yield across different crops
- Visualize results using charts for easy interpretation


Tools & Technologies Used:
- Python
- Pandas (data manipulation and analysis)
- NumPy (numerical operations)
- Matplotlib (data visualization)
- VS Code (development environment)


Project Structure:
AgriTech-Portfolio-Project/
│
├── data/
│   ├── farm_data_raw.csv
│   └── farm_data_cleaned.csv
│
├── outputs/
│   ├── crop_yield_summary.csv
│   └── fertilizer_yield_summary.csv
│
├── plots/
│   ├── crop_vs_yield.pn
│   └── fertilizer_vs_yield.png
│
├── scripts/
│   └── analysis.py
│
└── README.md


Data Description:
The dataset represents 150 farms. Each record contains:
- Farm ID
- Crop type (e.g., maize, rice, sorghum)
- Farm size (hectares)
- Fertilizer type (e.g., NPK, organic)
- Irrigation method (e.g., furrow, drip, sprinkler)
- Yield per hectare (tons/ha)

The data was simulated to demonstrate analytical workflows and does not represent real farms.


Key Analysis Performed:
- Data cleaning to ensure consistency and usability
- Calculation of average yield by fertilizer type
- Comparison of average yield across different crops
- Generation of summary tables for decision support
- Visualization of results using bar charts


Key Insights:
- Certain fertilizer types showed higher average yields compared to others
- Crop type had a noticeable influence on yield per hectare
- Visualizations made it easier to identify performance differences across farming practices


How to Run:
1. Clone the repository
2. Open the project folder in VS Code
3. Run the script located in scripts/analysis.py
4. Generated outputs and plots will be saved automatically



This project is part of my AgriTech learning journey and demonstrates my ability to organize data, perform basic agricultural analysis, and communicate results clearly using Python.

Markdown
![Crop Vs Yield](plots/Crop_Vs_Yield.png)