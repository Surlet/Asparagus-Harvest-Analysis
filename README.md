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

<h2>Skills used</h2>

<h3>SQL</h3>

<ul>
  <li>Checking for errors and inconsistencies in the dataset</li>
  <li>Correcting data types</li>
  <li>Correcting inconsistencies in the dataset</li>
  <li>Grouping records day</li>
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

