#!/usr/bin/env python3
import pandas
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
	timestamp_in_date_time_format = "{} {}".format(timestamp_from_file.split("_")[0], timestamp_from_file.split("_")[1].replace("-", ":"))
	return(timestamp_in_date_time_format)


def check_for_NULL_value(xenium_csv_data_value):
	"""
	This function will check to see if there is a NULL value from the CSV
	file.  IF so, it will store a NULL value for that data field in the 
	NGS stats DB
	"""
	NULL = "NULL"
	if not xenium_csv_data_value.strip():
		xenium_csv_data_modified_value = NULL
	else:
		xenium_csv_data_modified_value = xenium_csv_data_value
	return(xenium_csv_data_modified_value)


def create_xenium_values_statement(csv_file, csv_file_data):
	"""
	This function takes the data in the csv
	file and create the Xenium Values Statement 
	for insertion into the XENIUM Table
	in NGS_STATS
	"""
	
	# print("made it to the VALUES ROUTINE")
	xenium_csv_data = csv_file_data[0]
	print(xenium_csv_data)
	# print(type(xenium_csv_data))
	print(xenium_csv_data.estimated_number_of_false_positive_transcripts_per_cell_including_genomic_counts)
	print(type(xenium_csv_data.estimated_number_of_false_positive_transcripts_per_cell_including_genomic_counts))
	
	xenium_values_to_insert = "\"{}\", \"{}\", \"{}\", \"{}\", \"{}\", \"{}\", \"{}\", \"{}\", {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, \"{}\", {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}, {}".format(\
	csv_file.split("___")[2],\
	csv_file.split("/")[-1].split("___")[0],\
	convert_to_date_time(csv_file.split("___")[3]),\
	check_for_NULL_value(xenium_csv_data.cassette_name),\
	check_for_NULL_value(xenium_csv_data.region_name),\
	check_for_NULL_value(xenium_csv_data.panel_name),\
	check_for_NULL_value(xenium_csv_data.panel_design_id),\
	check_for_NULL_value(xenium_csv_data.predesigned_panel_id),\
	check_for_NULL_value(xenium_csv_data.region_area),\
	check_for_NULL_value(xenium_csv_data.total_cell_area),\
	check_for_NULL_value(xenium_csv_data.total_high_quality_decoded_transcripts),\
	check_for_NULL_value(xenium_csv_data.fraction_transcripts_decoded_q20),\
	check_for_NULL_value(xenium_csv_data.fraction_predesigned_transcripts_decoded_q20),\
	check_for_NULL_value(xenium_csv_data.fraction_custom_transcripts_decoded_q20),\
	check_for_NULL_value(xenium_csv_data.nuclear_transcripts_per_100um2),\
	check_for_NULL_value(xenium_csv_data.decoded_transcripts_per_100um2),\
	check_for_NULL_value(xenium_csv_data.adjusted_negative_control_probe_rate),\
	check_for_NULL_value(xenium_csv_data.adjusted_negative_control_codeword_rate),\
	check_for_NULL_value(xenium_csv_data.adjusted_genomic_control_probe_rate),\
	check_for_NULL_value(xenium_csv_data.negative_control_probe_counts_per_control_per_cell),\
	check_for_NULL_value(xenium_csv_data.genomic_control_probe_counts_per_control_per_cell),\
	check_for_NULL_value(xenium_csv_data.estimated_number_of_false_positive_transcripts_per_cell),\
	check_for_NULL_value(xenium_csv_data.estimated_number_of_false_positive_transcripts_per_cell_including_genomic_counts),\
	check_for_NULL_value(xenium_csv_data.num_cells_detected),\
	check_for_NULL_value(xenium_csv_data.fraction_empty_cells),\
	check_for_NULL_value(xenium_csv_data.cells_per_100um2),\
	check_for_NULL_value(xenium_csv_data.fraction_transcripts_assigned),\
	check_for_NULL_value(xenium_csv_data.median_genes_per_cell),\
	check_for_NULL_value(xenium_csv_data.median_predesigned_genes_per_cell),\
	check_for_NULL_value(xenium_csv_data.median_custom_genes_per_cell),\
	check_for_NULL_value(xenium_csv_data.median_transcripts_per_cell),\
	check_for_NULL_value(xenium_csv_data.median_predesigned_transcripts_per_cell),\
	check_for_NULL_value(xenium_csv_data.median_custom_transcripts_per_cell),\
	check_for_NULL_value(xenium_csv_data.thickness_transcripts_high_quality),\
	check_for_NULL_value(xenium_csv_data.stain_definition),\
	check_for_NULL_value(xenium_csv_data.segmented_cell_stain_frac),\
	check_for_NULL_value(xenium_csv_data.segmented_cell_boundary_frac),\
	check_for_NULL_value(xenium_csv_data.segmented_cell_interior_frac),\
	check_for_NULL_value(xenium_csv_data.segmented_cell_nuc_expansion_frac),\
	check_for_NULL_value(xenium_csv_data.segmented_cell_boundary_count),\
	check_for_NULL_value(xenium_csv_data.segmented_cell_interior_count),\
	check_for_NULL_value(xenium_csv_data.segmented_cell_nuc_expansion_count),\
	check_for_NULL_value(xenium_csv_data.fraction_of_ambiguous_nucleus_mask_pixels),\
	check_for_NULL_value(xenium_csv_data.fraction_of_ambiguous_cell_mask_pixels),\
	check_for_NULL_value(xenium_csv_data.fraction_of_nucleus_polygons_removed),\
	check_for_NULL_value(xenium_csv_data.fraction_of_cell_polygons_removed),\
	check_for_NULL_value(xenium_csv_data.fraction_of_nuclei_without_cell),\
	check_for_NULL_value(xenium_csv_data.number_of_cell_non_simple_polygons),\
	check_for_NULL_value(xenium_csv_data.number_of_cell_multi_polygons),\
	check_for_NULL_value(xenium_csv_data.number_of_nucleus_non_simple_polygons),\
	check_for_NULL_value(xenium_csv_data.number_of_nucleus_multi_polygons),\
	check_for_NULL_value(xenium_csv_data.segmented_cell_imported_frac),\
	check_for_NULL_value(xenium_csv_data.segmented_cell_imported_count))
	# print(xenium_values_to_insert)
	# sys.exit()
	return(xenium_values_to_insert)
	
	
	