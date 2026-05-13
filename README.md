<h1>Asparagus Harvest Analysis</h1> 

<h2>Introduction</h2>

<p>This analysis is for a agricultural company producing, packaging and selling green asparagus in Belgium. It operates in Spring from mid-April to mid-June. The aim of the analysis is to understand the evolution of the production week per week, and from a year to another. Another aim is to determine the proportion of the asparagus by quality and diametre.</p>

<p>Asparagus are divided in the following categories:</p>
<ul>
  <li>D: 2nd tier, used for soup</li>
  <li>C: 8 mm - 12 mm diameter</li>
  <li>B: 12 mm - 16 mm diameter</li>
  <li>A: 16 mm - 22 mm diameter</li>
  <li>AA: 22 mm +</li>
</ul>

<h3>About the dataset</h3>

<p>The data was collected from a sorting machine used to clean and sort the harvested asparagus. It records, for every sorting session, the amount of asparagus (in units and in weight) and its distribution in the different categories. It generates one CSV file for every day.</p>

<p>The sorting machine evaluates the quality and weight of an asparagus based on a photo it makes of the asparagus. Therefore, the weight is not measure with a lot of precision. This makes this data intersting to check the evolution in time, but it is not suited to compare with more precise data.</p>

<h2>Objective</h2>

<p>The objective of this analysis is to answer the following questions:</p>

<ol>
  <li>How has the harvest evolved over the years?</li>
  <li>What is the distribution of the different categories?</li>
  <li>How does the harvest and category distribution evolve during a year? Would it be advantageous to prolong the season?</li>
</ol>

<h2>Skills used</h2>

<h3>Python</h3>

<ul>
  <li>Cleaning and consolidating raw CSV data from multiple sources</li>
  <li>Detecting and handling inconsistent file structures.</li>
  <li>Validating dataset integrity before analysis.</li>
  <li>Standardizing column names and formats</li>
  <li>Handling empty or corrupted files gracefully.</li>
</ul>

<h3>SQL</h3>

<ul>
  <li>Checking for errors and inconsistencies in the dataset.</li>
  <li>Correcting data types.</li>
  <li>Correcting inconsistencies in the dataset.</li>
  <li>Grouping records per day.</li>
</ul>

<h3>Power BI</h3>

<ul>
  <li>Performed date transformations to extract yearly and weekly trends for more detailed temporal analysis.</li>
  <li>Developed a DAX measure to track the evolution of asparagus category proportions over time.</li>
  <li>Built interactive dashboards using charts and slicers to improve usability and support quick business insights.</li>
</ul>

<h2>Data extraction</h2>

<p>The data collected from the sorting machine was organised in hundred of different files, one for each day the machine was working. The first step ot he cleaning process is to combine all files into one CSV-file that can be analysed. I have used written a Python script to make this process quick.</p>

<p>The script checks every subfolder of the raw_data folder, checks for empty files or inconsistend format, and converts each file into a pandas dataframe, and adds all these dataframes into a list. It will subsequently concatenate all dataframes into a master dataframe, and finally export that dataframe in one combined CSV file. This file can now be cleaned in SQL.</p>

<h2>Data cleaning</h2>

<p>The file obtained with the Python script still contains a lot of unidentified, inconsistent or irrelevant information. Information like the field or producer was never correctly and consistently entered in the data and is by consequence, not useful. All these irrelevant columns are therefore dropped, keeping only the date, units, weight and category.</p>

<p>The data type for the date column needed to be corrected and the category names had to be made consistent in order to have the 5 categories listed above in this document.</p>

<p>The last cleaning step consisted in grouping the different sessions by day and by category</p>

<img width="468" height="119" alt="image" src="https://github.com/user-attachments/assets/0686ce0e-7235-4ae6-b132-fc51a4480882" />

<p>The data is now clean and ready to be analysed in Power BI.</p>

<h2>Data visualisation and analysis</h2>

<h3>1. How has the harvest evolved over the years?</h3>

<p>The harvest has grown after 2017 from around 20 tons to almost 65 tons in the record year of 2023. It has stabilised since then.</p>

<img width="915" height="465" alt="image" src="https://github.com/user-attachments/assets/26737da2-69b2-4c51-9c00-12d2b572d1f5" />

<h3>2. What is the distribution of the different categories?</h3>

<p>Category A, the thicker and more popular asparagus category represents around a third of the total harvest. The slightly thinner category B makes up another third of the production.</p>

<img width="386" height="208" alt="image" src="https://github.com/user-attachments/assets/ad28eb52-bbd6-4928-837b-284f4626b770" />

<h3>3. How does the harvest and category distribution evolve during a year? Would it be advantageous to prolong the season?</h3>

<p>There is a general trend: after a slow beginning, there is a peak appearing around weeks 18-20 (the first half of the month of May), depending on when the season actually starts. After week 20, the amount of harvested asparagus decreases until the end of the season.</p>

<img width="386" height="259" alt="image" src="https://github.com/user-attachments/assets/6859adeb-0ded-400c-85a7-f5ee1c2979f0" />

<p>There is a similar downward trend in the proportion of category A asparagus after week 20. Inversely, the thin, less commerciable category C asparagus are more numerous by the end of the season.</p>

<figure>
<img width="1076" height="259" alt="image" src="https://github.com/user-attachments/assets/761641ef-6411-4f39-b17c-78019ed68a84" />
<figcaption size=9><em>The proportion of category A asparagus in the year 2025.</em></figcaption>
</figure>

<h2>Conclusion</h2>

<p>This analysis shows a growth in production in the last ten years and also highlights a peak in production and in the proportion of the most commerciable asparagus around week 19. This is therefore the most crucial period of the season, and the production figures could be compared with the demand in the market. The idea of stopping the season around week 25 seems well founded, as we can notice a steady decrease in production up until that point.</p>
