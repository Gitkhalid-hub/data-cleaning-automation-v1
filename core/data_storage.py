# THE CLEANED DATA STORAGE STAGE.
import csv

class DataStorage:
	
	def save_csv(self, output_path, rows):
		
		if not rows:
			raise Exception(
				f"Save Error, Cannot save empty data"
			)
		
		output_path.parent.mkdir(parents=True, exist_ok=True)
		
		first_row = rows[0]
		column_names = first_row.keys()
		
		with open(output_path, mode="w", encoding="utf-8", newline="") as file:
			writer = csv.DictWriter(
				file,
				fieldnames=column_names
			)
			
			writer.writeheader()
			writer.writerows(rows)
		
		return output_path