# THE DATA VALIDATION STAGE.

class DataValidator:
	
	def validate(self, rows):
		
		if not rows:
			raise Exception(
				f"Validation Error, Rows cannot be empty!"
			)
		
		first_row = rows[0]
		column_names = first_row.keys()
		
		if not column_names:
			raise Exception(
				f"Validation Error, columns cannot be empty!"
			)
			
		for row in rows:
			if row.keys() != column_names:
				raise Exception(
					f"Inconsistent Row Error, Length of rows must match length of columns!"
				)
					
		return True