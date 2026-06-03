# THE DATA LOADING STAGE.

import csv

class DataLoader:
	
	def load_csv(self, input_path):
		
		#check if file path exists.
		if not input_path.exists():
			raise Exception(
				f"Input path must exist!: {input_path}"
			)
		
		# check if input file is not emtpy.
		if input_path.stat().st_size == 0:
			raise Exception(
				f"Input file cannot be empty!: {input_path}"
			)
		
		with open(input_path, mode="r", encoding="utf-8") as file:
			# Convert the entire CSV into a list of dictionaries
			dataset = list(csv.DictReader(file))
			
			# Loop through each row (each row is a dictionary)
			if not dataset:
				raise Exception(
					f"The data cannot be empty, some rows must be loaded!"
				)
			return dataset
				