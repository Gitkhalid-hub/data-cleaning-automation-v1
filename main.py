# THE ORCHESTRATION STAGE.

from pathlib import Path

from core.data_loader import DataLoader
from core.data_cleaner import DataCleaner
from core.data_validator import DataValidator
from core.data_storage import DataStorage


input_path = Path("raw_data/messy_data.csv")
output_path = Path("clean_data/cleaned_data.csv")

data_loader = DataLoader()
data_cleaner = DataCleaner()
data_validator = DataValidator()
data_storage = DataStorage()

try:
	raw_rows = data_loader.load_csv(input_path)
	
	total_rows_before = len(raw_rows)
	
	cleaned_rows, cleaning_summary = data_cleaner.clean(raw_rows)
	
	data_validator.validate(cleaned_rows)
	
	saved_path = data_storage.save_csv(output_path, cleaned_rows)
	
	total_rows_after = len(cleaned_rows)
	
	print("SUCCESSFUL!")
	
	print("\n=== CLEANING SUMMARY ===")
	
	print(f"Total rows before cleaning: {total_rows_before}")
	print(f"Total rows after cleaning: {total_rows_after}")
	print(
		f"Duplicates Removed: "
		f"{cleaning_summary['duplicates_removed']}"
	)
	print(
		f"Missing Values Handled: "
		f"{cleaning_summary['missing_values_handled']}"
	)
	print(f"Output Path: {saved_path}")

except Exception as error:
	print("FAILED!")
	print(error)