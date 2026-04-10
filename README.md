# Climate Change Indicators: Trends and Correlations

[cite_start]This project explores the relationships between greenhouse gas emissions (CO₂, methane, or CO₂ equivalent) and various socio-economic/environmental indicators[cite: 1, 5]. [cite_start]The analysis focuses on countries from different income groups to understand how these relationships have evolved over time[cite: 5, 25].

## Project Overview
[cite_start]The report analyzes data from the World Bank to identify correlations and rates of change over two 20-year intervals: **1980-2000** and **2000-2020**[cite: 6, 31]. [cite_start]Bootstrapping is applied to verify the statistical significance of these trends[cite: 7, 61].

### Key Indicators Analyzed:
* [cite_start]CO₂ emissions (metric tons per capita) [cite: 20]
* [cite_start]GDP per capita (constant US$) [cite: 21]
* [cite_start]Renewable energy consumption (% of total final energy consumption) [cite: 22]
* [cite_start]Urban population (% of total) [cite: 23]
* [cite_start]Forest area (% of land area) [cite: 24]

## Selected Countries by Income Group
* [cite_start]**High Income:** Germany, Saudi Arabia [cite: 27]
* [cite_start]**Middle Income:** Brazil, Nigeria [cite: 28]
* [cite_start]**Low Income:** Angola, Bangladesh [cite: 29]

## Key Findings
* [cite_start]**Decoupling in High-Income Countries:** A weakening correlation between GDP and emissions in countries like Germany indicates a shift toward renewable energy and efficiency[cite: 62, 65].
* [cite_start]**Carbon-Intensive Growth:** In low-income countries, emissions still track GDP closely, showing that economic growth remains tied to carbon output[cite: 83].
* [cite_start]**Rate of Change:** High-income countries have seen a decline in emission rates, whereas low-income countries continue to show an increase[cite: 40].

## Technologies Used
* [cite_start]**Data Processing:** Python (Pandas) 
* [cite_start]**Statistical Analysis:** Pearson correlation coefficients and Bootstrapping (10,000 resamples) [cite: 34, 61]
* [cite_start]**Data Source:** World Bank Climate Change Data 

## How to Run the Analysis
1. Clone the repository.
2. Ensure you have `pandas`, `matplotlib`, and `numpy` installed.
3. [cite_start]Run the Jupyter Notebook or Python script to generate the correlation tables and plots[cite: 9, 30].

---
[cite_start]**Author:** Mariam Binta Esha [cite: 2]
