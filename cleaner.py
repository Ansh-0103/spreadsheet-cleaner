import pandas as pd
import sys

def load_data(path):
    return pd.read_csv(path)

def clean_text(df):
    for col in df.columns:
        if pd.api.types.is_string_dtype(df[col]):
            df[col] = df[col].str.strip().str.lower()
    return df

def clean_numbers(df, columns):
    for col in columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df

def clean_dates(df,columns):
    for col in columns:
        df[col]=pd.to_datetime(df[col],errors="coerce")
    return df    


def remove_duplicates(df):
    return df.drop_duplicates()


def save_data(df, path):
    df.to_csv(path, index=False)


def main():
    if len(sys.argv) < 2:
        print("Usage: python cleaner.py yourfile.csv")
        return

    input_file = sys.argv[1]
    if not input_file.lower().endswith(".csv"):
        print("Error: input file must end with .csv")
        return

    output_file = input_file[:-4] + "_clean.csv"

    df = load_data(input_file)
    rows_before = len(df)

    df = clean_text(df)
    df = clean_numbers(df,["amount"])
    df = clean_dates(df,["date"])
    df = remove_duplicates(df)
    rows_after = len(df)

    save_data(df, output_file)

    print("Rows before:", rows_before)
    print("Rows after:", rows_after)
    print("Duplicates removed:", rows_before - rows_after)
    print("Saved to", output_file)
    print("Missing values per column:")
    print(df.isna().sum())


if __name__ == "__main__":
    main()