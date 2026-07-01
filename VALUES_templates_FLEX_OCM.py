#!/usr/bin/env python3

import csv
import sys

def convert_percentage(percentage_of_value):
	"""
	This function takes away the percent symbol on percentage data
	and converts the data to a float data type for storage
	in NGS_STATS
	"""
	converted_percentage_of_value = round((float(percentage_of_value[:-1]) / 100), 5)
	return(converted_percentage_of_value)


def remove_commas(numpy_value):
	"""
	This function removes commas from integer/string data and 
	converts this data to integer
	"""
	numpy_to_str_value = str(numpy_value)
	if ("," in numpy_to_str_value):
		integer_value_without_commas = numpy_to_str_value.replace(",", "")
		return(integer_value_without_commas)
	else:
		return(numpy_to_str_value)
	
	
def convert_to_date_time(timestamp_from_file):
	"""
	This function converts the timestamp
	from the file name and converts it
	to datetime format for the 10X DB tables
	"""
	
	print(timestamp_from_file)
	
	timestamp_in_date_time_format = "{} {}".format(timestamp_from_file.split("_")[0], timestamp_from_file.split("_")[1].replace("-", ":"))
	return(timestamp_in_date_time_format)


def check_for_NULL_value(flex_ocm_csv_data_value):
	"""
	This function will check to see if there is a NULL value from the CSV
	file.  IF so, it will store a NULL value for that data field in the 
	NGS stats DB
	"""
	
	if flex_ocm_csv_data_value is None:
		flex_ocm_csv_data_modified_value = None
	else:
		flex_ocm_csv_data_modified_value = flex_ocm_csv_data_value
	return(flex_ocm_csv_data_modified_value)


def create_flex_values_statement(csv_file, csv_file_data):
	"""
	This function takes the data in the csv
	file and create the Xenium Values Statement 
	for insertion into the XENIUM Table
	in NGS_STATS
	"""
	
	# print("made it to the VALUES ROUTINE")
	flex_ocm_csv_data = csv_file_data
	print(flex_ocm_csv_data)
	print(csv_file)
	# print(xenium_csv_data.estimated_number_of_false_positive_transcripts_per_cell_including_genomic_counts)
	# print(type(xenium_csv_data.estimated_number_of_false_positive_transcripts_per_cell_including_genomic_counts))
	
	
	flex_values_to_insert = "\"{}\", \"{}\", \"{}\", \"{}\", {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}".format(\
	csv_file.split("___")[2],\
	csv_file.split("___")[3],\
	csv_file.split("/")[-1].split("___")[0],\
	convert_to_date_time(csv_file.split("___")[4]),\
	check_for_NULL_value(flex_ocm_csv_data.gex_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex_confidently_mapped_reads_in_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex_estimated_umis_from_genomic_dna),\
	check_for_NULL_value(flex_ocm_csv_data.gex_estimated_umis_from_genomic_dna_per_unspliced_probe),\
	check_for_NULL_value(flex_ocm_csv_data.gex_median_umi_counts_per_cell),\
	check_for_NULL_value(flex_ocm_csv_data.gex_median_genes_per_cell),\
	check_for_NULL_value(flex_ocm_csv_data.gex_number_of_reads_in_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex_reads_confidently_mapped_to_filtered_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex_reads_confidently_mapped_to_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex_reads_half_mapped_to_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex_reads_mapped_to_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex_reads_split_mapped_to_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex_total_genes_detected),\
	check_for_NULL_value(flex_ocm_csv_data.gex_number_of_reads),\
	check_for_NULL_value(flex_ocm_csv_data.gex_q30_gem_barcodes),\
	check_for_NULL_value(flex_ocm_csv_data.gex_q30_rna_read),\
	check_for_NULL_value(flex_ocm_csv_data.gex_q30_umi),\
	check_for_NULL_value(flex_ocm_csv_data.gex_q30_barcodes),\
	check_for_NULL_value(flex_ocm_csv_data.gex_q30_probe_barcodes),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_confidently_mapped_reads_in_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_fraction_of_initial_cell_barcodes_passing_high_occupancy_gem_filtering),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_mean_reads_per_cell),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_number_of_reads),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_number_of_reads_in_the_library),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_reads_confidently_mapped_to_filtered_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_reads_confidently_mapped_to_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_reads_half_mapped_to_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_reads_mapped_to_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_reads_split_mapped_to_probe_set),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_sequencing_saturation),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_valid_gem_barcodes),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_valid_umi_sequences),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_valid_barcodes),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_valid_probe_barcodes))
	return(flex_values_to_insert)
	
	
def create_ocm_values_statement(csv_file, csv_file_data):
	"""
	This function takes the data in the csv
	file and create the Xenium Values Statement 
	for insertion into the XENIUM Table
	in NGS_STATS
	"""
	
	# print("made it to the VALUES ROUTINE")
	flex_ocm_csv_data = csv_file_data
	print(flex_ocm_csv_data)
	print(csv_file)
	
	ocm_values_to_insert = "\"{}\", \"{}\", \"{}\", \"{}\", {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}".format(\
	csv_file.split("___")[2],\
	csv_file.split("___")[3],\
	csv_file.split("/")[-1].split("___")[0],\
	convert_to_date_time(csv_file.split("___")[4]),\
	check_for_NULL_value(flex_ocm_csv_data.gex_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex_confidently_mapped_antisense),\
	check_for_NULL_value(flex_ocm_csv_data.gex_confidently_mapped_reads_in_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex_confidently_mapped_to_exonic_regions),\
	check_for_NULL_value(flex_ocm_csv_data.gex_confidently_mapped_to_genome),\
	check_for_NULL_value(flex_ocm_csv_data.gex_confidently_mapped_to_intergenic_regions),\
	check_for_NULL_value(flex_ocm_csv_data.gex_confidently_mapped_to_intronic_regions),\
	check_for_NULL_value(flex_ocm_csv_data.gex_confidently_mapped_to_transcriptome),\
	check_for_NULL_value(flex_ocm_csv_data.gex_mapped_to_genome),\
	check_for_NULL_value(flex_ocm_csv_data.gex_median_umi_counts_per_cell),\
	check_for_NULL_value(flex_ocm_csv_data.gex_median_genes_per_cell),\
	check_for_NULL_value(flex_ocm_csv_data.gex_number_of_reads_in_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex_total_genes_detected),\
	check_for_NULL_value(flex_ocm_csv_data.gex_number_of_reads),\
	check_for_NULL_value(flex_ocm_csv_data.gex_q30_rna_read),\
	check_for_NULL_value(flex_ocm_csv_data.gex_q30_umi),\
	check_for_NULL_value(flex_ocm_csv_data.gex_q30_barcodes),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_confidently_mapped_antisense),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_confidently_mapped_reads_in_cells),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_confidently_mapped_to_exonic_regions),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_confidently_mapped_to_genome),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_confidently_mapped_to_intergenic_regions),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_confidently_mapped_to_intronic_regions),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_confidently_mapped_to_transcriptome),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_mapped_to_genome),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_mean_reads_per_cell),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_number_of_reads),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_number_of_reads_in_the_library),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_sequencing_saturation),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_valid_umi_sequences),\
	check_for_NULL_value(flex_ocm_csv_data.gex1_valid_barcodes))
	return(ocm_values_to_insert)

	
	