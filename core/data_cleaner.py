# THE DATA TRANSFORMATION STAGE.

class DataCleaner:
	
	def normalize_columns(self, rows):
		
		# create cleaned rows list
		cleaned_rows = []
		
		for row in rows:
			new_row = {}
			
			for column_name, value in row.items():
				cleaned_columns_name = column_name.strip().lower()
				
				new_row[cleaned_columns_name] = value
				
			cleaned_rows.append(new_row)
			
		return cleaned_rows
	
	def clean_whitespace(self, rows):
		
		cleaned_rows = []
		
		for row in rows:
			
			cleaned_row = {}
			
			for column, value in row.items():
				if isinstance(value, str):
					cleaned_value = value.strip()
				else:
					cleaned_value = value
					
				cleaned_row[column] = cleaned_value
			
			cleaned_rows.append(cleaned_row)
			
		return cleaned_rows
	
	def fill_missing_values(self, rows, replacement="N/A"):
		
		missing_values_handled = 0
		
		for row in rows:
			
			for column, value in row.items():
				
				if value == "":
					row[column] = replacement
					missing_values_handled += 1
					
		return rows, missing_values_handled
	
	def remove_duplicates(self, rows):
		
		seen_rows = set()
		
		unique_rows = []
		
		duplicates_removed = 0
		
		for row in rows:
			hashable_row = tuple(row.items())
			
			if hashable_row in seen_rows:
				duplicates_removed += 1
				continue
				
			seen_rows.add(hashable_row)
			unique_rows.append(row)
		
		return unique_rows, duplicates_removed
	
	def clean(self, rows):
		
		rows = self.normalize_columns(rows)
		
		rows = self.clean_whitespace(rows)
		
		rows, missing_values_handled = self.fill_missing_values(rows)
		
		rows, duplicates_removed = self.remove_duplicates(rows)
		
		cleaning_summary = {
			"missing_values_handled": missing_values_handled,
			"duplicates_removed": duplicates_removed
		}
		
		return rows, cleaning_summary