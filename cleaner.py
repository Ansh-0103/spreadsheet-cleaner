import pandas as pd

def load_data(path):
    return pd.read_csv(path)

def clean_text(df):
    for col in df.columns:
        if pd.api.types.is_string_dtype(df[col]):
            df[col] = df[col].str.strip().str.lower()
    return df


def remove_duplicates(df):
    return df.drop_duplicates()


def save_data(df, path):
    df.to_csv(path, index=False)


def main():
    input_file = "messy_data.csv"
    output_file = "messy_clean.csv"

    df = load_data(input_file)
    rows_before = len(df)

    df = clean_text(df)
    df = remove_duplicates(df)
    rows_after = len(df)

    save_data(df, output_file)

    print("Rows before:", rows_before)
    print("Rows after:", rows_after)
    print("Duplicates removed:", rows_before - rows_after)
    print("Saved to", output_file)


if __name__ == "__main__":
    main()