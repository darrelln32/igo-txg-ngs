#!/usr/bin/env python3

import csv
from dataclasses import make_dataclass
from typing import List

def create_dataclass_from_csv(file_path: str):
	with open(file_path, mode = "r", newline = "", encoding='utf-8') as f:
		reader = csv.reader(f)
		try:
			headers = next(reader)  # Read the first line as headers
		except StopIteration:
			return None # Handle empty file
		
		# Define field names with a default type (e.g., str)
		# You might need logic to infer actual types from data if needed
		fields = [(header, type(header)) for header in headers]
		
		print(fields)
		
		# Dynamically create the dataclass
		DynamicCSVData = make_dataclass('DynamicCSVData', fields)
		
		# Read the rest of the data into dataclass instances
		data_list: List[DynamicCSVData] = []
		for row in reader:
			if len(row) == len(headers):
				# Instantiate the dataclass with row values
				data_list.append(DynamicCSVData(*row))
			else:
				print(f"Skipping row due to length mismatch: {row}")
				
		return data_list
	
	
####  test for
	
# Example usage:
# Assuming a 'users.csv' file with headers: "firstname,lastname,age" and data
data = create_dataclass_from_csv("/Users/naborsd/Desktop/xenium_sample_data_tracker/test_dataclass/13135_DZ_4.metrics_summary.csv")
if data:
	for row_obj in data:
		print(row_obj.run_name, row_obj.region_area)
		
print(data)