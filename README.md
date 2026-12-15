# Empowering Data: Women's Education & Healthcare Autonomy

<img width="356" height="253" alt="Screenshot2026-12-0311 40 21AM" src="https://github.com/user-attachments/assets/f11036be-4deb-4503-aac2-f1252770c10f" />

**Demo (.zip):** https://github.com/Nihu-Wihu/Empowering-Data/archive/refs/heads/main.zip

### How to Run the Demo
1. Download and unzip the project using the **Demo** link above.
2. Open a terminal inside the unzipped `Empowering-Data-main` folder.
3. Install the required libraries and run the script:
   ```bash
   pip install -r requirements.txt
   python main.py
   ```

A data storytelling project using Python, `pandas`, and `matplotlib` to explore how women's secondary and higher education connects to personal healthcare decision-making power in India (compared globally and with Nigeria) from 2000 to the present.

### Project Features
This project includes:
- **Setting:** India (28 states and 8 union territories across urban and rural regions) from 2000 to the present, a period of major education and public health reforms.
- **Characters:** Women of reproductive and working age (ages 15–49) navigating unpaid domestic labor, agricultural/informal work, and multi-generational family structures.
- **Context:** Examines the impact of policies like India's Right to Education Act (2009) and the National Health Mission alongside traditional joint-family decision-making norms.
- **Visual Graph:** A 3D `matplotlib` scatter plot comparing secondary/higher education attainment (`ED_attainment_secondary_higher_p`) against healthcare decision-making autonomy (`DP_decide_health_p`) over time (`year`).
- **Research Question:** *In India from 2000 to the present, does an increase in women's secondary and higher education correlate with greater personal decision-making power over their own healthcare, or do cultural and regional barriers limit that impact?*

### Extensions 
- **Extension #2 (Color Data by Numerical Value of a Third Column):** Mapped the `year` column to the `viridis` colormap (`c=allData["year"]`) so viewers can track progression across decades at a glance.
- **3D Visualization (`mpl_toolkits.mplot3d`):** Extended the standard 2D scatter plot into three dimensions (`projection="3d"`) to display education, healthcare autonomy, and year simultaneously.

### Attributions
- **LivWell Dataset (Well-Being of Women in 52 Countries):** Uploaded on Kaggle by Konrad Banachewicz (`https://www.kaggle.com/datasets/konradb/wellbeing-of-women-in-52-countries`).
- **Starter Code & Console Utilities (`GWCutilities.py`):** Provided by Girls Who Code.

---

## File Overview

### ← GWCutilities.py
A collection of utility functions for formatting output to the console.

### ← livwell135.csv
A subset of 135 columns from the LivWell dataset containing data on the well-being of women in 52 countries.

### ← livwell175.csv
A subset of 175 columns from the LivWell dataset containing additional indicators on the well-being of women across 52 countries.
