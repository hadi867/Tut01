import pandas as pd
import os

file_path = "C:\\Users\\hp\\Desktop\\assignment1\\input_Make Groups.xlsx"   # Change path if needed
df = pd.read_excel(file_path, sheet_name=0)

df = df[['Roll', 'Name', 'Email']]

df['Branch'] = df['Roll'].astype(str).str[4:6]

output_dir = "output_groups"
os.makedirs(output_dir, exist_ok=True)

for branch, branch_data in df.groupby("Branch"):
    branch_file = os.path.join(output_dir, f"{branch}.csv")
    branch_data.to_csv(branch_file, index=False)

def create_groups(df, num_groups, method="branchwise"):
    """
    method = "branchwise" -> Round robin distribution across branches
    method = "uniform"    -> Fill groups with maximum students from one branch
    """
    groups = [[] for _ in range(num_groups)]
    
    if method == "branchwise":
        branch_groups = {b: d.values.tolist() for b, d in df.groupby("Branch")}
        g_idx = 0
        while any(branch_groups.values()):
            for b in list(branch_groups.keys()):
                if branch_groups[b]:
                    groups[g_idx % num_groups].append(branch_groups[b].pop(0))
                    g_idx += 1
    
    elif method == "uniform":
        for _, d in df.groupby("Branch"):
            for row in d.values.tolist():
                smallest = min(groups, key=len)
                smallest.append(row)
    return groups
def save_groups(groups, method, df):
    method_dir = os.path.join(output_dir, method)
    os.makedirs(method_dir, exist_ok=True)
    for i, g in enumerate(groups, start=1):
        g_df = pd.DataFrame(g, columns=df.columns)
        g_df.to_csv(os.path.join(method_dir, f"G{i}.csv"), index=False)

 
def group_stats(groups, method, df):
    stats = []
    print(f"\n {method.upper()} GROUPS SUMMARY:\n" + "-"*40)
    for i, g in enumerate(groups, start=1):
        g_df = pd.DataFrame(g, columns=df.columns)
        counts = g_df['Branch'].value_counts().to_dict()
        counts['Total'] = len(g_df)
        counts['Group'] = f"G{i}"
        stats.append(counts)

    
        print(f"\n Group {i} ({len(g_df)} students):")
        print(g_df[['Roll', 'Name', 'Branch']].to_string(index=False))

        
        print("Branch Count:", {k: v for k, v in counts.items() if k not in ["Total", "Group"]})

    stats_df = pd.DataFrame(stats).fillna(0).set_index("Group")
    stats_df.to_csv(os.path.join(output_dir, f"{method}_stats.csv"))
    return stats_df

if __name__ == "__main__":
    num_groups = int(input("Enter the number of groups: "))

    
    print("\nSelect Grouping Method:")
    print("1. Branchwise Mix (Round Robin)")
    print("2. Uniform Mix (Clustered by Branch)")
    print("3. Both\n")
    
    choice = input("Enter choice (1/2/3): ").strip()

    if choice == "1":
        branchwise_groups = create_groups(df, num_groups, method="branchwise")
        save_groups(branchwise_groups, "branchwise", df)
        branchwise_stats = group_stats(branchwise_groups, "branchwise", df)
        print(f"\n Branchwise groups created into {num_groups} groups.")
        
    elif choice == "2":
        uniform_groups = create_groups(df, num_groups, method="uniform")
        save_groups(uniform_groups, "uniform", df)
        uniform_stats = group_stats(uniform_groups, "uniform", df)
        print(f"\n Uniform mix groups created into {num_groups} groups.")
        
    elif choice == "3":
        branchwise_groups = create_groups(df, num_groups, method="branchwise")
        save_groups(branchwise_groups, "branchwise", df)
        branchwise_stats = group_stats(branchwise_groups, "branchwise", df)

        uniform_groups = create_groups(df, num_groups, method="uniform")
        save_groups(uniform_groups, "uniform", df)
        uniform_stats = group_stats(uniform_groups, "uniform", df)

        print(f"\n Both Branchwise and Uniform mix groups created into {num_groups} groups.")
        
    else:
        print(" Invalid choice. Please run again.")
