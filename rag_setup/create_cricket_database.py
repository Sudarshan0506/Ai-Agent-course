"""
Script to convert cricket.csv to text format for RAG database.
Reads the CSV and creates a formatted text document for each row.
Works with any column names.
"""

import pandas as pd
from pathlib import Path


def create_cricket_text_database(csv_path: str, output_path: str):
    """
    Convert cricket CSV into a text file with formatted documents.
    Each row becomes a formatted text entry.
    """
    # Read as text so values such as 183* or 5/27 stay as written
    df = pd.read_csv(csv_path, dtype=str)
    df.columns = df.columns.str.strip()

    # Drop unnamed index columns left over from earlier exports
    df = df.loc[:, ~df.columns.str.startswith("Unnamed")]

    documents = []

    for _, row in df.iterrows():
        # Keep only the fields that have a value
        fields = {
            col: str(val).strip()
            for col, val in row.items()
            if pd.notna(val) and str(val).strip() not in ("", "-")
        }
        if not fields:
            continue

        details = "\n".join(f"- {col}: {val}" for col, val in fields.items())
        summary = ", ".join(f"{col} is {val}" for col, val in fields.items())

        document_text = f"""Cricket Record:
{details}

In this cricket record, {summary}."""

        documents.append(document_text)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n\n---\n\n".join(documents))

    print(f"Successfully created {output_path}")
    print(f"Converted {len(documents)} records from {csv_path}")
    return len(documents)


if __name__ == "__main__":
    # Define paths
    script_dir = Path(__file__).parent
    csv_path = script_dir.parent / "data" / "cricket.csv"
    output_path = script_dir.parent / "data" / "cricket_database.txt"

    # Create the text database
    num_items = create_cricket_text_database(str(csv_path), str(output_path))
    print(f"\nOutput file location: {output_path}")
    print(f"Total records processed: {num_items}")