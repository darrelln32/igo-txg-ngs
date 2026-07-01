#!/usr/bin/env python3

import sys

# These are functions to create the insert statements


def create_flex_insert_statement(flex_record_to_insert):
	"""
	This function creates the INSERT statement for GEX Flex Chemistry
	"""
	flex_insert_statement = "REPLACE INTO `ngs_stats`.`10x_flex` (\
	`igo_sample_id`,\
	`flex_sample_id`,\
	`run_id`,\
	`csv_timestamp`,\
	`gex_cells`,\
	`gex_confidently_mapped_reads_in_cells`,\
	`gex_estimated_umis_from_genomic_dna`,\
	`gex_estimated_umis_from_genomic_dna_per_unspliced_probe`,\
	`gex_median_umi_counts_per_cell`,\
	`gex_median_genes_per_cell`,\
	`gex_number_of_reads_in_cells`,\
	`gex_reads_confidently_mapped_to_filtered_probe_set`,\
	`gex_reads_confidently_mapped_to_probe_set`,\
	`gex_reads_half_mapped_to_probe_set`,\
	`gex_reads_mapped_to_probe_set`,\
	`gex_reads_split_mapped_to_probe_set`,\
	`gex_total_genes_detected`,\
	`gex_number_of_reads`,\
	`gex_q30_gem_barcodes`,\
	`gex_q30_rna_read`,\
	`gex_q30_umi`,\
	`gex_q30_barcodes`,\
	`gex_q30_probe_barcodes`,\
	`gex1_cells`,\
	`gex1_confidently_mapped_reads_in_cells`,\
	`gex1_fraction_initial_cell_barcodes_pass_hi_occupancy_gem_filter`,\
	`gex1_mean_reads_per_cell`,\
	`gex1_number_of_reads`,\
	`gex1_number_of_reads_in_the_library`,\
	`gex1_reads_confidently_mapped_to_filtered_probe_set`,\
	`gex1_reads_confidently_mapped_to_probe_set`,\
	`gex1_reads_half_mapped_to_probe_set`,\
	`gex1_reads_mapped_to_probe_set`,\
	`gex1_reads_split_mapped_to_probe_set`,\
	`gex1_sequencing_saturation`,\
	`gex1_valid_gem_barcodes`,\
	`gex1_valid_umi_sequences`,\
	`gex1_valid_barcodes`,\
	`gex1_valid_probe_barcodes`) VALUES ({});".format(flex_record_to_insert)
	return(flex_insert_statement)


def create_ocm_insert_statement(ocm_record_to_insert):
	"""
	This function creates the INSERT statement for GEX On Chip Multiplexing
	"""
	ocm_insert_statement = "REPLACE INTO `ngs_stats`.`10x_ocm` (\
	`igo_sample_id`,\
	`ocm_sample_id`,\
	`run_id`,\
	`csv_timestamp`,\
	`gex_cells`,\
	`gex_confidently_mapped_antisense`,\
	`gex_confidently_mapped_reads_in_cells`,\
	`gex_confidently_mapped_to_exonic_regions`,\
	`gex_confidently_mapped_to_genome`,\
	`gex_confidently_mapped_to_intergenic_regions`,\
	`gex_confidently_mapped_to_intronic_regions`,\
	`gex_confidently_mapped_to_transcriptome`,\
	`gex_mapped_to_genome`,\
	`gex_median_umi_counts_per_cell`,\
	`gex_median_genes_per_cell`,\
	`gex_number_of_reads_in_cells`,\
	`gex_total_genes_detected`,\
	`gex_number_of_reads`,\
	`gex_q30_rna_read`,\
	`gex_q30_umi`,\
	`gex_q30_barcodes`,\
	`gex1_cells`,\
	`gex1_confidently_mapped_antisense`,\
	`gex1_confidently_mapped_reads_in_cells`,\
	`gex1_confidently_mapped_to_exonic_regions`,\
	`gex1_confidently_mapped_to_genome`,\
	`gex1_confidently_mapped_to_intergenic_regions`,\
	`gex1_confidently_mapped_to_intronic_regions`,\
	`gex1_confidently_mapped_to_transcriptome`,\
	`gex1_mapped_to_genome`,\
	`gex1_mean_reads_per_cell`,\
	`gex1_number_of_reads`,\
	`gex1_number_of_reads_in_the_library`,\
	`gex1_sequencing_saturation`,\
	`gex1_valid_umi_sequences`,\
	`gex1_valid_barcodes`) VALUES ({});".format(ocm_record_to_insert)
	return(ocm_insert_statement)

