import pandas as pd
import glob
import os

# --- Configuration ---

PATH = r'C:\Portfolio\Asparagus-Harvest-Analysis\raw_data'
FILE_ENCODING = "latin-1"
FILE_SEPARATOR = ";"
OUTPUT_FILENAME = os.path.join(PATH, "combined_harvest_data.csv")
STANDARD_COLUMNS = ["id_unk", "date_depart", "heure_depart", "int_ch", "int_unk", 
                    "int2_unk", "unites", "poids_en_kg", "id_rec", "dt_unk", "zero_unk", 
                    "date_fin", "date_fin_2", "heure_fin", "champ", "categorie"]

# ---------------------

all_files = glob.glob(os.path.join(PATH, "**", "*.csv"), recursive=True)
df_list = []
problem_files_count = 0
problem_files_list = []

print(f"Total files found: {len(all_files)}files \n")

# --- Identifying problem files, converting files in dataframes and adding to df_list ---

for filename in all_files:
    try:
        #1. Attempt to read the file with known successful parameters
        df = pd.read_csv(
            filename,
            encoding=FILE_ENCODING,
            sep=FILE_SEPARATOR,
        )

        #2. Checking for consistency in the amount of columns
        if len(df.columns) != len(STANDARD_COLUMNS):
            print(f"⚠️ Column count mismatch in {filename}. Skipping.")
            print(f"   Found {len(df.columns)} columns, expected {len(STANDARD_COLUMNS)}.")
            problem_files_count += 1
            problem_files_list.append(filename)
            continue

        df.columns = STANDARD_COLUMNS

        #3. Checking for empty files
        if df.empty:
            print(f"⏩ Empty file skipped: {filename}")
            problem_files_count += 1
            problem_files_list.append(filename)
            continue

        df_list.append(df)

    #4. Checking for files with inconsistent structure
    except pd.errors.ParserError as e:
        print(f"\n❌ **Parser error file: {filename}")
        print(f"   Reason: {e}")
        print("   -> **ACTION REQUIRED:** Inspect this file for inconsistent delimiters or columns.")
        problem_files_count += 1
        problem_files_list.append(filename)

    #5. Checking for other errors
    except Exception as e:
        print(f"\n❌ Other error file: {filename}")
        print(f"   Reason: {e}")
        problem_files_count += 1
        problem_files_list.append(filename)

# --- Concatenation and Output ---

if df_list:
    combined_df = pd.concat(df_list, ignore_index=True)

    #Output the result
    combined_df.to_csv(
        OUTPUT_FILENAME,
        index=False,
        sep=FILE_SEPARATOR,
        encoding="utf-8"
    )

    print("\n" + "=" * 50)
    print("SUMMARY:")
    print(f"✅ Successfully loaded and combined {len(df_list)} files.")
    print(f"❌ {problem_files_count} files were skipped or had errors.")
    for file in problem_files_list:
        print(file)
    print(f"💾 Data saved to: {OUTPUT_FILENAME}")
    print("="*50)