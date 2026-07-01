"""
Parse a 10x Genomics FLEX metrics CSV into a Flex dataclass.

The CSV has columns: Category, Library Type, Grouped By, Group Name, Metric Name, Metric Value
- Rows with Category="Cells" and no Group Name → gex_* fields
- Rows with Category="Library", Grouped By="Physical library ID", Group Name="GEX_1" → gex1_* fields
"""

import pandas as pd
from dataclasses import dataclass


@dataclass
class Flex:
    gex_cells: int = 0
    gex_confidently_mapped_reads_in_cells: float = 0.0
    gex_estimated_umis_from_genomic_dna: float = 0.0
    gex_estimated_umis_from_genomic_dna_per_unspliced_probe: int = 0
    gex_median_umi_counts_per_cell: int = 0
    gex_median_genes_per_cell: int = 0
    gex_number_of_reads_in_cells: int = 0
    gex_reads_confidently_mapped_to_filtered_probe_set: float = 0.0
    gex_reads_confidently_mapped_to_probe_set: float = 0.0
    gex_reads_half_mapped_to_probe_set: float = 0.0
    gex_reads_mapped_to_probe_set: float = 0.0
    gex_reads_split_mapped_to_probe_set: float = 0.0
    gex_total_genes_detected: int = 0
    gex_number_of_reads: int = 0
    gex_q30_gem_barcodes: float = 0.0
    gex_q30_rna_read: float = 0.0
    gex_q30_umi: float = 0.0
    gex_q30_barcodes: float = 0.0
    gex_q30_probe_barcodes: float = 0.0
    gex1_cells: int = 0
    gex1_confidently_mapped_reads_in_cells: float = 0.0
    gex1_fraction_of_initial_cell_barcodes_passing_high_occupancy_gem_filtering: float = 0.0
    gex1_mean_reads_per_cell: int = 0
    gex1_number_of_reads: int = 0
    gex1_number_of_reads_in_the_library: int = 0
    gex1_reads_confidently_mapped_to_filtered_probe_set: float = 0.0
    gex1_reads_confidently_mapped_to_probe_set: float = 0.0
    gex1_reads_half_mapped_to_probe_set: float = 0.0
    gex1_reads_mapped_to_probe_set: float = 0.0
    gex1_reads_split_mapped_to_probe_set: float = 0.0
    gex1_sequencing_saturation: float = 0.0
    gex1_valid_gem_barcodes: float = 0.0
    gex1_valid_umi_sequences: float = 0.0
    gex1_valid_barcodes: float = 0.0
    gex1_valid_probe_barcodes: float = 0.0


def _normalize_metric_name(name: str) -> str:
    """Convert a human-readable metric name to a snake_case field key."""
    return (
        name.strip()
        .lower()
        .replace(" ", "_")
        .replace("-", "_")
        .replace("/", "_")
        .replace("(", "")
        .replace(")", "")
        .replace(",", "")
        .replace(".", "")
    )


# Maps normalized CSV metric names → Flex field names.
# gex_* rows come from Category="Cells" (no Group Name).
# gex1_* rows come from Category="Library", Group Name="GEX_1".
GEX_METRIC_MAP: dict[str, str] = {
    "cells":                                                    "gex_cells",
    "confidently_mapped_reads_in_cells":                        "gex_confidently_mapped_reads_in_cells",
    "estimated_umis_from_genomic_dna":                          "gex_estimated_umis_from_genomic_dna",
    "estimated_umis_from_genomic_dna_per_unspliced_probe":      "gex_estimated_umis_from_genomic_dna_per_unspliced_probe",
    "median_umi_counts_per_cell":                               "gex_median_umi_counts_per_cell",
    "median_genes_per_cell":                                    "gex_median_genes_per_cell",
    "number_of_reads_in_cells":                                 "gex_number_of_reads_in_cells",
    "reads_confidently_mapped_to_filtered_probe_set":           "gex_reads_confidently_mapped_to_filtered_probe_set",
    "reads_confidently_mapped_to_probe_set":                    "gex_reads_confidently_mapped_to_probe_set",
    "reads_half_mapped_to_probe_set":                           "gex_reads_half_mapped_to_probe_set",
    "reads_mapped_to_probe_set":                                "gex_reads_mapped_to_probe_set",
    "reads_split_mapped_to_probe_set":                          "gex_reads_split_mapped_to_probe_set",
    "total_genes_detected":                                     "gex_total_genes_detected",
}

# Library-level (Fastq ID group) metrics → gex_* fields
GEX_FASTQ_METRIC_MAP: dict[str, str] = {
    "number_of_reads":      "gex_number_of_reads",
    "q30_gem_barcodes":     "gex_q30_gem_barcodes",
    "q30_rna_read":         "gex_q30_rna_read",
    "q30_umi":              "gex_q30_umi",
    "q30_barcodes":         "gex_q30_barcodes",
    "q30_probe_barcodes":   "gex_q30_probe_barcodes",
}

GEX1_METRIC_MAP: dict[str, str] = {
    "cells":                                                                    "gex1_cells",
    "confidently_mapped_reads_in_cells":                                        "gex1_confidently_mapped_reads_in_cells",
    "fraction_of_initial_cell_barcodes_passing_high_occupancy_gem_filtering":   "gex1_fraction_of_initial_cell_barcodes_passing_high_occupancy_gem_filtering",
    "mean_reads_per_cell":                                                      "gex1_mean_reads_per_cell",
    "number_of_reads":                                                          "gex1_number_of_reads",
    "number_of_reads_in_the_library":                                           "gex1_number_of_reads_in_the_library",
    "reads_confidently_mapped_to_filtered_probe_set":                           "gex1_reads_confidently_mapped_to_filtered_probe_set",
    "reads_confidently_mapped_to_probe_set":                                    "gex1_reads_confidently_mapped_to_probe_set",
    "reads_half_mapped_to_probe_set":                                           "gex1_reads_half_mapped_to_probe_set",
    "reads_mapped_to_probe_set":                                                "gex1_reads_mapped_to_probe_set",
    "reads_split_mapped_to_probe_set":                                          "gex1_reads_split_mapped_to_probe_set",
    "sequencing_saturation":                                                    "gex1_sequencing_saturation",
    "valid_gem_barcodes":                                                       "gex1_valid_gem_barcodes",
    "valid_umi_sequences":                                                      "gex1_valid_umi_sequences",
    "valid_barcodes":                                                           "gex1_valid_barcodes",
    "valid_probe_barcodes":                                                     "gex1_valid_probe_barcodes",
}


def _set_field(flex: Flex, field: str, raw_value) -> None:
    """Cast raw_value to the annotated type of field and assign it."""
    field_type = Flex.__dataclass_fields__[field].type
    # Resolve the type string to an actual type
    type_map = {"int": int, "float": float, "str": str}
    cast = type_map.get(field_type, float)
    setattr(flex, field, cast(raw_value))


def parse_flex_csv(csv_path: str) -> Flex:
    """Read a FLEX metrics CSV and return a populated Flex dataclass."""
    df = pd.read_csv(csv_path)

    # Normalise column names so we can reference them safely
    df.columns = [c.strip() for c in df.columns]

    flex = Flex()

    for _, row in df.iterrows():
        category    = str(row.get("Category", "")).strip()
        grouped_by  = str(row.get("Grouped By", "")).strip()
        group_name  = str(row.get("Group Name", "")).strip()
        metric_name = str(row.get("Metric Name", "")).strip()
        metric_val  = row.get("Metric Value")

        norm = _normalize_metric_name(metric_name)

        # ── gex_* (Cells-level, no grouping) ──────────────────────────────
        if category == "Cells" and grouped_by in ("", "nan") and group_name in ("", "nan"):
            if norm in GEX_METRIC_MAP:
                _set_field(flex, GEX_METRIC_MAP[norm], metric_val)

        # ── gex_* (Library-level, Fastq ID grouping) ──────────────────────
        elif category == "Library" and grouped_by == "Fastq ID":
            if norm in GEX_FASTQ_METRIC_MAP:
                _set_field(flex, GEX_FASTQ_METRIC_MAP[norm], metric_val)

        # ── gex1_* (Library-level, Physical library ID = GEX_1) ───────────
        elif (
            category == "Library"
            and grouped_by == "Physical library ID"
            and group_name == "GEX_1"
        ):
            if norm in GEX1_METRIC_MAP:
                _set_field(flex, GEX1_METRIC_MAP[norm], metric_val)

    return(flex)

