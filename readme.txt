📘 Student Grouping Program

This project creates student groups from an Excel file (`input_Make Groups.xlsx`).  
It supports two grouping methods:
1. Branchwise Mix (Round Robin) – distributes students from each branch evenly across groups.  
2. Uniform Mix (Clustered by Branch) – fills groups by clustering students of the same branch.  
3. Both – generates both types of groupings.


📂 Input
- Excel file with student details in the format:  
  - Roll  
  - Name  
  - Email  

Branch is extracted from characters 5–6 of the Roll number.

▶️ Usage
Run the script:
    tut01.py

You will be prompted to:
- Enter the number of groups  
- Choose grouping method (1/2/3)

📊 Output
- Groups are saved in the `output_groups/` folder:
  - `branchwise/` → Branchwise mix CSV files  
  - `uniform/` → Uniform mix CSV files  
- Statistics are also saved:
  - `branchwise_stats.csv`  
  - `uniform_stats.csv`

