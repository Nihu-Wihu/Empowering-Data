# This code is written in python
# The pandas library is used for data processing and to read data files
import pandas as pd 
#The matplotlib library is used to plot histograms and scatter plots
import matplotlib.pyplot as plt
# The GWCutilities has functions to help format data printed to the console
import GWCutilities as util
import mpl_toolkits.mplot3d as mplot3d

# Read a comma separated values (CSV) files into a variable
# as a pandas DataFrame
lwd=pd.read_csv("livwell135.csv")

print("SETTING")
print("• India is located in South Asia and is the world's most populous country, spanning 28 states and 8 union territories across both bustling cities and rural agricultural regions.")
print("• This data focuses on the time period from 2000 to the present, an era of rapid economic modernization and major national education and public health initiatives.")
print("• The LivWell135 dataset compiles sub-national survey records across India's diverse states, highlighting regional differences in healthcare and education access.")
input("\nPress Enter to learn about the Characters...\n")

print("CHARACTERS")
print("• This data represents women of reproductive and working age (primarily ages 15–49) living across rural villages and urban neighborhoods in India.")
print("• Many of these women balance unpaid domestic work, childcare, and agricultural or informal labor alongside household expectations.")
print("• In multi-generational households, decisions about healthcare and finances are often shared with—or made by—husbands or elders rather than the woman alone.")
input("\nPress Enter to explore the Context...\n")

print("CONTEXT")
print("• Educational Policy: India's Right to Education Act (2009) made schooling a fundamental right for children ages 6–14, fueling a sharp rise in girls' secondary school enrollment.")
print("• Cultural & Family Traditions: Traditional norms and joint-family structures have historically positioned men or older relatives as the primary decision-makers for healthcare visits.")
print("• Health Initiatives: Programs like the National Health Mission (launched after 2005) expanded access to clinics and maternal healthcare across rural and urban communities.")
input("\nPress Enter to see the Research Question...\n")

print("RESEARCH QUESTION")
print("In India from 2000 to the present, does an increase in women's secondary and higher education correlate with greater personal decision-making power over their own healthcare, or do cultural and regional barriers limit that impact?\n")
input("\nPress Enter to see how India compares to Nigeria...\n")

print("COMPARISON WITH NIGERIA")
print("• To put India's trend into global perspective, we can compare it to Nigeria, the most populous country in Africa, which also experienced major education and health reforms after 2000.")
print("• While both countries show a positive link between women's secondary education and having a say in their own healthcare, the scatter plot reveals how regional and cultural differences shape the exact pace of change in each nation.\n")

# Add Step 1 code here:
listOfcountries = lwd["country_name"].unique()
#print(util.vformat_list(listOfcountries))

allData = lwd

cmap = plt.get_cmap("viridis")
plt.set_cmap(cmap)

ax = plt.axes(projection="3d")

# create a scatter plot
ax.scatter(allData["ED_attainment_secondary_higher_p"], allData["DP_decide_health_p"], allData["year"], c=allData["year"])

# add a title to the plot
ax.set_title("Secondary Education vs. Healthcare Decision Power Over Time")

#Label the x-axis
ax.set_xlabel("Women with secondary or higher education (%)")

# label the y-axis
ax.set_ylabel("Women who have final say on their health care (%)")
ax.set_zlabel("Year")

# show the plot
plt.show()