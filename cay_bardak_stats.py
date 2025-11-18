import pandas as pd

df = pd.read_csv("cay_bardagi_log.csv")

print("\n=== TOTAL ROWS ===")
print(len(df))


# -------------------------------------------------------
# 1. How many times each soru_tipi appears?
# -------------------------------------------------------
print("\n=== Soru Tipi Counts ===")
print(df["soru_tipi"].value_counts())


# -------------------------------------------------------
# 2. final_correct ratio (one per run)
# -------------------------------------------------------
print("\n=== Final Correct Ratio (per run_id) ===")

# get unique final_correct per run
final_per_run = df.groupby("run_id")["final_correct"].max()

correct_ratio = final_per_run.mean()
print(f"Correct ratio: {correct_ratio:.2f}")

print("\nNumber of runs:", len(final_per_run))
print("Correct:", (final_per_run == True).sum())
print("Incorrect:", (final_per_run == False).sum())


# -------------------------------------------------------
# 3. Answer ratio of each 4 possibilities
# -------------------------------------------------------
print("\n=== Answer Ratio (All Answer Values) ===")
print(df["answer"].value_counts(normalize=True))


# -------------------------------------------------------
# 4. How many times each final_main appears (once per run)
# -------------------------------------------------------
print("\n=== Final Main Word Counts (unique per run) ===")

final_main_per_run = df.groupby("run_id")["final_main"].first()
print(final_main_per_run.value_counts())


print("\n=== Average Rows Per Run ===")
rows_per_run = df.groupby("run_id").size()
avg_rows = rows_per_run.mean()
print(f"Average number of rows/questions per run: {avg_rows:.2f}")

print("\nRows per each run_id:")
print(rows_per_run)