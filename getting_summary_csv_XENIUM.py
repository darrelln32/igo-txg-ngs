    #!/usr/bin/env python3

import glob
import sys
import os
import csv
import time
from subprocess import call
from datetime import datetime





def get_timestamp(xenium_project_metrics_summary_csv):
	"""
	This routine will grab the timestamp of the summary file
	"""
	print(xenium_project_metrics_summary_csv)
	mtimestamp = os.path.getmtime(xenium_project_metrics_summary_csv)
	# grab the timestamp to put into a filename
	mtimestamp_datetime = datetime.fromtimestamp(mtimestamp)
	xenium_project_metrics_summary_csv_timestamp = mtimestamp_datetime.strftime("%Y-%m-%d_%H-%M-%S")
	return(xenium_project_metrics_summary_csv_timestamp)


	
def get_real_sample_id(summary_csv):
	"""
	"""
	sample_section_of_summary_csv = summary_csv.split("/")[6]
	# print(sample_section_of_summary_csv)
	
	if ((sample_section_of_summary_csv[:7] == "Sample_") and ("__" in sample_section_of_summary_csv)):
		real_sample_id = sample_section_of_summary_csv.split("__")[0][7:]
	elif (sample_section_of_summary_csv[:7] == "Sample_"):
		real_sample_id = sample_section_of_summary_csv[7:]
		
	# print("REAL SAMPLE ID >>>> {} ".format(real_sample_id))
	return(real_sample_id)
	

	
def copy_renamed_xenium_project_metrics_summary_csv_to_stats(xenium_project_metrics_summary_csv, renamed_xenium_project_metrics_summary_csv):
	"""
	"""
	# copy summary file to stats foler with new name
	copy_summary_csv = "cp -rv {} /home/nabors/STATS/CELLRANGER/{}".format(xenium_project_metrics_summary_csv, renamed_xenium_project_metrics_summary_csv)
	print(copy_summary_csv)
	call(copy_summary_csv, shell = True)
	

	
def rename_xenium_project_metrics_summary_csvs(xenium_project_metrics_summary_csvs):
	"""
	"""
	print(xenium_project_metrics_summary_csvs)
	
	# get the meta data to rename the csv file
	for xenium_project_metrics_summary_csv in xenium_project_metrics_summary_csvs:
		#
		run_id = xenium_project_metrics_summary_csv.split("/")[5]
		project_id = xenium_project_metrics_summary_csv.split("/")[4][8:]
		sample_id = xenium_project_metrics_summary_csv.split("/")[6].split("__")[2]
		xenium_project_metrics_summary_csv_timestamp = get_timestamp(xenium_project_metrics_summary_csv)
		print(run_id)
		print(project_id)
		print(sample_id)
		print(xenium_project_metrics_summary_csv_timestamp)
		renamed_xenium_project_metrics_summary_csv = "{}___{}___{}___{}___XENIUM.csv".format(run_id, project_id, sample_id, xenium_project_metrics_summary_csv_timestamp)
		print(renamed_xenium_project_metrics_summary_csv)
		copy_renamed_xenium_project_metrics_summary_csv_to_stats(xenium_project_metrics_summary_csv, renamed_xenium_project_metrics_summary_csv)
		
		
		
	
	sys.exit()
		
	
	


	
	
	




def main(run_path_id):
	"""
	This is the main routine.  
	Here, we take in the run ID and determine how
	the metric summary files should be named.
	Then, the files are copied and renamed and
	stored in another directory to be parsed.
	"""
	
	print(run_path_id)
	
	
	xenium_project_metrics_summary_csvs_directory =  "{}/*/metrics_summary.csv".format(run_path_id)
	xenium_project_metrics_summary_csvs = glob.glob(xenium_project_metrics_summary_csvs_directory)

	rename_xenium_project_metrics_summary_csvs(xenium_project_metrics_summary_csvs)
	
	
	
if __name__ == "__main__":
	"""
	This script grabs the metric summary csv files from a run directory in /igo/staging/CELLRANGER and renames them
	so that they may be parsed by a script that posts those stats to NGS_STATS on igodb.mskcc.org
	"""
	# grab the run directory name where the csv files are stored
	run_path_id = sys.argv[1]
	main(run_path_id)