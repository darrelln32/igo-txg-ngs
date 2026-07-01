#!/usr/bin/env python3

import os
from subprocess import call
import sys
import csv
import pickle
from dataclasses import dataclass
from collections import OrderedDict
import glob
import shutil
import pathlib

# setting up the data classes for the sample sheet structure for launching the metrics
@dataclass
class Sample:
	sample_id: str
	genome: str
	recipe: str
	project: str
	
# this list contains the headers of the columns.  we will access the data using these listings
data_headers = list()

class GetSampleData:
	#
	def __init__(self):
		self.all_sample_ids = list()
		self.all_samples = list()
		self.duplicate_sample = ""

		

		
	# let's grab the sample sheet and run info to store into the data classes
	# the sample sheet is in csv file format
	def get_samples_ss(self, sample_sheet):
		
		global data_headers
		
		csv_sample_data = list()
		testing = list()
		with open(sample_sheet) as csv_file:
			csv_reader = csv.reader(csv_file, delimiter = ",")
			got_data = False
			# once we find the "Lane" header, let's store the header row and the data
			for row in csv_reader:
				if (row[0] == "Lane"):
					got_data = True
					data_headers = row
					print(data_headers)
				elif (row[0] != "Lane") and got_data:
					# do not process hWGS, DLP, 10X samples or MissionBio - they have their own processes - Do not PROCESS any POOLEDNORMAL Samples
					if ("POOLEDNORMAL" in row[data_headers.index("Sample_Project")]):
						continue
					self.all_sample_ids.append(row[data_headers.index("Sample_ID")])
					# check for duplicate samples in the sample sheet
					self.duplicate_sample = self.check_this_sample(row[data_headers.index("Sample_ID")], self.all_sample_ids)
					if not self.duplicate_sample:
						sr = Sample(row[data_headers.index("Sample_ID")], row[data_headers.index("Sample_Plate")], row[data_headers.index("Sample_Well")], row[data_headers.index("Sample_Project")])
						self.all_samples.append(sr)
				else:
					continue
		return(self.all_samples)
	
	
	# checking for duplicate reads in the sample sheet
	@staticmethod
	def check_this_sample(sample_id, all_sample_ids):
		#
		x = 0
		duplicate_sample = False
		x = all_sample_ids.count(sample_id)
		if (x > 1):
			duplicate_sample = True
		return(duplicate_sample)
	
	
	