#!/usr/bin/env python3

import csv
from dataclasses import make_dataclass
from typing import List
import sys

def create_dataclass_from_csv(file_path: str):
	"""
	"""
	
	with open(file_path, mode = "r", newline = "", encoding = "utf-8") as f:
		reader = csv.reader(f)
		try:
			headers = next(reader)  # Read the first line as headers
		except StopIteration:
			return None # Handle empty file
		
		print(headers)
		
		# Define field names with a default type (e.g., str)
		# You might need logic to infer actual types from data if needed
		fields = [(header, type(header)) for header in headers]
		
		print(fields)
		
		# Dynamically create the dataclass
		XeniumCSVData = make_dataclass('XeniumCSVData', fields)
		
		# Read the rest of the data into dataclass instances
		data_list: List[XeniumCSVData] = []
		for row in reader:
			if len(row) == len(headers):
				# Instantiate the dataclass with row values
				data_list.append(XeniumCSVData(*row))
			else:
				print(f"Skipping row due to length mismatch: {row}")
				
		return(data_list)
	