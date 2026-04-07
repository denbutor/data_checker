import pandas as pd
import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from src.engine import CheckerEngine

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_path = os.path.join(base_dir, "data", "input", "Process_list.csv")
    output_path = os.path.join(base_dir, "data", "output", "Processed_Result.csv")

    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found.")
        return

    df = pd.read_csv(input_path, sep=None, engine='python', encoding='utf-8-sig')
    df.columns = [str(c).strip().lower() for c in df.columns]

    engine = CheckerEngine()
    print("Processing all rows without AI (Rule-based)...")
    result_df = engine.run(df)

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    result_df.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"Done! Results saved to {output_path}")

if __name__ == "__main__":
    main()