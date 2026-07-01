#!/usr/bin/env python3

import pandas as pd
import glob
import sys
import os
import csv
import time
from subprocess import call
from datetime import datetime
from GetSampleData import GetSampleData



def get_timestamp(summary_csv):
	"""
	This routine will grab the timestamp of the summary file
	"""
	print(summary_csv)
	mtimestamp = os.path.getmtime(summary_csv)
	# grab the timestamp to put into a filename
	mtimestamp_datetime = datetime.fromtimestamp(mtimestamp)
	summary_csv_timestamp = mtimestamp_datetime.strftime("%Y-%m-%d_%H-%M-%S")
	return(summary_csv_timestamp)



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

	

def rename_cellranger_csv(run_id, sample, summary_csv_timestamp, pipeline):
	"""
	"""
	# create the renamed file string
	renamed_summary_csv = "{}___P{}___{}___{}___{}.csv".format(run_id, sample.project[8:], sample.sample_id, summary_csv_timestamp, pipeline)
	return(renamed_summary_csv)


	
def copy_file_to_stats(original_and_renamed_summary_csv):
	"""
	"""
	# copy summary file to stats foler with new name
	copy_summary_csv = "cp -rv {} /home/nabors/STATS/CELLRANGER/{}".format(original_and_renamed_summary_csv[0], original_and_renamed_summary_csv[1])
	print(copy_summary_csv)
	call(copy_summary_csv, shell = True)
	
	
	
def determine_visium_type(summary_csv):
	"""
	"""
	#
	probe_tester = "Reads Mapped to Probe Set"
	hd_tester = "Number of Squares Under Tissue 2 µm"
	
	summary_csv_columns = pd.read_csv(summary_csv, index_col = 0, nrows = 0).columns.tolist()
	
	if (probe_tester in summary_csv_columns) and (hd_tester in summary_csv_columns):
		pipeline = "VISIUM_HD_FFPE"
	elif (probe_tester in summary_csv_columns) and (hd_tester not in summary_csv_columns) :
		pipeline = "VISIUM_FFPE"
	elif (probe_tester not in summary_csv_columns) and (hd_tester in summary_csv_columns) :
		pipeline = "VISIUM_HD"
	else:
		pipeline = "VISIUM"
		
	return(pipeline)

	
def analyse_cellranger_summary_csv(sample, summary_csv, run_id):
	"""
	"""
	print(" we are in the cellranger summary routine")
	
	original_and_renamed_summary_csvs = list()
	renamed_summary_csv = ""
	
	# lets go get that time stamp!
	summary_csv_timestamp = get_timestamp(summary_csv)
	#  big IF/ELSE statement - will determine what function we use to parse 
	if ("GEX" in sample.recipe) and ("Multiome" not in sample.recipe):
		pipeline = "GEX"
		# print(sample.recipe)
		renamed_summary_csv = rename_cellranger_csv(run_id, sample, summary_csv_timestamp, pipeline)
		# break
	elif ("GEX" in sample.recipe) and ("Multiome" in sample.recipe):
		pipeline = "ARC"
		# print(sample.recipe)
		renamed_summary_csv = rename_cellranger_csv(run_id, sample, summary_csv_timestamp, pipeline)
		# break
	elif ("ATAC" in sample.recipe) and ("Multiome" not in sample.recipe):
		pipeline = "ATAC"
		# print(sample.recipe)
		renamed_summary_csv = rename_cellranger_csv(run_id, sample, summary_csv_timestamp, pipeline)
		# break
	elif ("ATAC" in sample.recipe) and ("Multiome" in sample.recipe):
		pipeline = "ARC"
		# print(sample.recipe)
		renamed_summary_csv = rename_cellranger_csv(run_id, sample, summary_csv_timestamp, pipeline)
		# break
	elif ("TCR" in sample.recipe):
		pipeline = "TCR"
		# print(sample.recipe)
		renamed_summary_csv = rename_cellranger_csv(run_id, sample, summary_csv_timestamp, pipeline)
		# break
	elif ("BCR" in sample.recipe):
		pipeline = "BCR"
		# print(sample.recipe)
		renamed_summary_csv = rename_cellranger_csv(run_id, sample, summary_csv_timestamp, pipeline)
		# break
	elif ("Visium" in sample.recipe):
		# print("VISIUM or VISIUM_FFPE")
		# print(sample.recipe)
		pipeline = determine_visium_type(summary_csv)
		renamed_summary_csv = rename_cellranger_csv(run_id, sample, summary_csv_timestamp, pipeline)
		
	original_and_renamed_summary_csvs.append([summary_csv, renamed_summary_csv])
	return(original_and_renamed_summary_csvs)

	
def set_feature_barcoding_extension(feature_barcoding_summary_csv):
	"""
	"""
	library_type = pd.read_csv(feature_barcoding_summary_csv, usecols = ["Library Type"])
	library_type_list = library_type["Library Type"].tolist()
	
	# print(library_type_list)
	
	if ("Antibody Capture") in library_type_list:
		feature_barcoding_extension = "ABC"
	
	return(feature_barcoding_extension)
	
	
def determine_feature_barcoding_library_type(feature_barcoding_summary_csv, sample_recipe):
	"""
	This routine gets the library type of a csv file that has been processed 
	thru the cellranger multi pipeline which includes:
	Antibody Capture
	Multiplexing Capture
	"""
	
	# for Flex and OCM, we will use the recipe name to determine the extension of the csv file
	if ("-Flex" in sample_recipe):
		feature_barcoding_extension = "FLEX"
	elif ("-OCM" in sample_recipe):
		feature_barcoding_extension = "OCM"
	else:
		feature_barcoding_extension = "ABC"
	
	return(feature_barcoding_extension)
	
		
def analyse_feature_barcoding_summary_csv(sample, run_id):
	"""
	"""
	print("^^^^^^^^^^^**************************&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&&$$$$$$$$$$$$$$$$$$$$$")
	# feature_barcoding_summary_csvs_per_sample = list()
	# grab the project number and point it to the pipeline folder
	feature_barcoding_summary_csvs_directory = "/igo/staging/CELLRANGER/{}/{}/*/outs/per_sample_outs/*/metrics_summary.csv".format(run_id, sample.project)
	feature_barcoding_summary_csvs = glob.glob(feature_barcoding_summary_csvs_directory)
	print(feature_barcoding_summary_csvs_directory)
	print(feature_barcoding_summary_csvs)
		
	# print(s.translate({ord('b'): None}))
	
	#cmo_sample_id = sample.sample_id.translate({ord("_FB"): None})
	#cmo_sample_id = sample.sample_id.replace("_FB", "")
	
	if ("SC_Chromium-FB-" in sample.recipe):
		cmo_sample_id = sample.sample_id.split("_FB_IGO_")[0]
		gex_sample_id = "{}_IGO_{}".format(cmo_sample_id, sample.sample_id.split("_FB_IGO_")[1])
	else:
		cmo_sample_id = sample.sample_id.split("_IGO_")[0]
		gex_sample_id = sample.sample_id

	sample_recipe = sample.recipe
	# [i for i in test_list if subs in i]
	
	
	# trick the script, sample name is not matching
	# cmo_sample_id = "HD2-2_AAP5_IGO_18562_1"
	feature_barcoding_summary_csvs_per_sample = [feature_barcoding_summary_csv for feature_barcoding_summary_csv in feature_barcoding_summary_csvs if cmo_sample_id in feature_barcoding_summary_csv]
	
	# for feature_barcoding_summary_csv in feature_barcoding_summary_csvs:
		# if cmo_sample_id in feature_barcoding_summary_csv:
			# feature_barcoding_summary_csvs_per_sample.append(feature_barcoding_summary_csv)
	
	print("THIS IS THE SAMPLE NAME FOLDER IN THE FEATURE BARCODING SAMPLE")
	print(cmo_sample_id)
	print(gex_sample_id)
	print(feature_barcoding_summary_csvs_per_sample)
	
	original_and_renamed_summary_csvs = list()
	
	for feature_barcoding_summary_csv in feature_barcoding_summary_csvs_per_sample:
		#
		feature_barcoding_extension = determine_feature_barcoding_library_type(feature_barcoding_summary_csv, sample_recipe)
		print(feature_barcoding_extension)
		timestamp = get_timestamp(feature_barcoding_summary_csv)
		print(timestamp)
		feature_barcoding_sample = feature_barcoding_summary_csv.split("/")[9]
		print(feature_barcoding_sample)
	
		renamed_feature_barcoding_summary_csv = "{}___P{}___{}___{}___{}___{}.csv".format(run_id, sample.project[8:], gex_sample_id, feature_barcoding_sample, timestamp, feature_barcoding_extension)
		print(renamed_feature_barcoding_summary_csv)
		original_and_renamed_summary_csvs.append([feature_barcoding_summary_csv, renamed_feature_barcoding_summary_csv])
		print(feature_barcoding_summary_csvs_per_sample)
		
		print(original_and_renamed_summary_csvs)
	return(original_and_renamed_summary_csvs)

	

	
def analyse_metric_summary_csvs(samples, summary_csvs, run_id):
	"""
	This works!  but i want it to be more efficient
	"""
	# feature_barcoding_samples = list()
	
	line_count = 0
	
	FLEX_OCM_FB = ["-FB-", "-Flex", "-OCM"]
	
	for sample in samples:
		original_and_renamed_summary_csvs = list()
		# print("<<<<<<<<<<<<<<<<<<<   SAMPLE DIVIDER LINE   >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
		# print("SAMPLE ID FROM SAMPLE_SHEET >>>>> {}".format(sample.sample_id))
		if any(s in sample.recipe for s in FLEX_OCM_FB):
			print("this is a feature barcoding sample")
			original_and_renamed_summary_csvs = analyse_feature_barcoding_summary_csv(sample, run_id)
		else:
			for summary_csv in summary_csvs:
				if (sample.sample_id in summary_csv):
					# print("FOUND IT! The recipe is >>>>>> {}".format(sample.recipe))
					original_and_renamed_summary_csvs = analyse_cellranger_summary_csv(sample, summary_csv, run_id)
					
		print(original_and_renamed_summary_csvs)
		line_count += 1
		
		for original_and_renamed_summary_csv in original_and_renamed_summary_csvs:
			copy_file_to_stats(original_and_renamed_summary_csv)
			
	print(line_count)
	
	
	
def main(run_id):
	"""
	This is the main routine.  
	Here, we take in the run ID and determine how
	the metric summary files should be named.
	Then, the files are copied and renamed and
	stored in another directory to be parsed.
	"""
	gsd = GetSampleData()
	
	cellranger_outs_dir =  "/igo/staging/CELLRANGER/{}/*/*/outs/*summary.csv".format(run_id)
	
	print(run_id)
	print(cellranger_outs_dir)
	
	
	# grab a list of the metrics csv files
	summary_csvs = glob.glob(cellranger_outs_dir)
	print(summary_csvs)
	
	#grab the sample sheet from the fastq directory
	# sample_sheet = "/igo/delivery/FASTQ/{}/Reports/SampleSheet.csv".format(run_id)
	sample_sheet = "/igo/staging/FASTQ/{}/Reports/SampleSheet.csv".format(run_id)

	#open ssample sheet 
	samples = gsd.get_samples_ss(sample_sheet)
	print(samples)
	
	print(len(samples))
	
	analyse_metric_summary_csvs(samples, summary_csvs, run_id)
	
	
if __name__ == "__main__":
	"""
	This script grabs the metric summary csv files from a run directory in /igo/staging/CELLRANGER and renames them
	so that they may be parsed by a script that posts those stats to NGS_STATS on igodb.mskcc.org
	"""
	# grab the run directory name where the csv files are stored
	run_id = sys.argv[1]
	main(run_id)