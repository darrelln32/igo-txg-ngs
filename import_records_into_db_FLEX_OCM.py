#!/usr/bin/env python3
import mysql.connector
import glob
import sys
import os
import csv
from dataclasses import dataclass
from dataclass_csv import DataclassReader

from INSERT_templates_FLEX_OCM import create_flex_insert_statement, create_ocm_insert_statement
from VALUES_templates_FLEX_OCM import create_flex_values_statement, create_ocm_values_statement
from ocm_parser import parse_ocm_csv
from flex_parser import parse_flex_csv

# make DB connection global
# database credentials
cnx = mysql.connector.MySQLConnection(user = "ngs_stats", password = "CliffsOfInsanity87!", host = "localhost", database = "ngs_stats")
cursor = cnx.cursor()



def get_all_csv_files(run_id):
	"""
	This function grabs the csv metrics summary files 
	to be parsed and stored in NGS_STATS
	"""
	# grab the renamed metrics summary csv files
	csv_directory = "/home/nabors/STATS/CELLRANGER/{}*.csv".format(run_id)
	csv_files = glob.glob(csv_directory)
	# print(csv_files)
	return(csv_files)

	
def post_csv_data_to_db(csv_files):
	"""
	This function grabs the metric summary csv file,
	parses the data and then stores the data into the
	NGS_STATS database
	"""
	
	for csv_file in csv_files:
		print(csv_file)
		cellranger_case = csv_file.split("___")[-1:][0]
		# print(cellranger_case)
		if (cellranger_case == "FLEX.csv"):
			csv_file_data = parse_flex_csv(csv_file)
		elif (cellranger_case == "OCM.csv"):
			csv_file_data = parse_ocm_csv(csv_file)
		else:
			continue
			
		#print(csv_file_data)
		#print(csv_file_data.gex_cells)
		#print(csv_file_data.gex1_sequencing_saturation)
		#sys.exit()
		
		# decision statements to choose the right function for the type of
		# metrics summary file
		if cellranger_case == "FLEX.csv":
			insert_statement = post_flex_data_to_db(csv_file, csv_file_data)
		elif cellranger_case == "OCM.csv":
			insert_statement = post_ocm_data_to_db(csv_file, csv_file_data)
		# commit record to db
		cursor.execute(insert_statement)
		cnx.commit()
		
		
				
def post_flex_data_to_db(csv_file, csv_file_data):
	"""
	This function take the csv file, parses it and stores
	the data into the FLEX data table.
	"""
	values_statement = create_flex_values_statement(csv_file, csv_file_data)
	print(values_statement)
	insert_statement = create_flex_insert_statement(values_statement)
	return(insert_statement)


def post_ocm_data_to_db(csv_file, csv_file_data):
	"""
	This function take the csv file, parses it and stores
	the data into the OCM data table.
	"""
	values_statement = create_ocm_values_statement(csv_file, csv_file_data)
	print(values_statement)
	insert_statement = create_ocm_insert_statement(values_statement)
	return(insert_statement)









def main(run_id):
	"""
	This is main function.  It will take the run_id
	and get the cvs files of the metrics from 10X pipelines
	and pass those data of to the correct functions for 
	parsing
	"""
	print("Getting CSV files for run >> {}".format(run_id))

	csv_files = get_all_csv_files(run_id)
	
	post_csv_data_to_db(csv_files)



if __name__ == "__main__":
	"""
	This script finds the metrics summary csv files
	and parses them and inserts those data
	into NGS_STATS
	"""
	# grab the run ID
	run_id = sys.argv[1]
	
	main(run_id)
	