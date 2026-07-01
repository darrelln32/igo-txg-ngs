"""
Parse a 10x Genomics multi-library metrics CSV into an ABC dataclass.

CSV structure:
  Category | Library Type | Grouped By | Group Name | Metric Name | Metric Value

Mapping logic:
  - abc_*         : Category=Cells,   Library Type=Antibody Capture, Grouped By=NaN
  - gex_*         : Category=Cells,   Library Type=Gene Expression,  Grouped By=NaN
  - abc1_*        : Category=Library, Library Type=Antibody Capture, Group Name=ABC_1
"""

import csv
import math
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ABC:
    abc_cells: int
    abc_fraction_antibody_reads: float = 0.0
    abc_mean_antibody_reads_usable_per_cell: int = 0
    abc_median_umi_counts_per_cell: int = 0
    abc_number_of_reads_in_cells: int = 0
    gex_cells: int = 0
    gex_median_umi_counts_per_cell: int = 0
    gex_median_genes_per_cell: int = 0
    gex_total_genes_detected: int = 0
    abc1_antibody_reads_in_cells: float = 0.0
    abc1_cells: int = 0
    abc1_fraction_antibody_reads: float = 0.0
    abc1_fraction_antibody_reads_in_aggregate_barcodes: float = 0.0
    abc1_fraction_antibody_reads_usable: float = 0.0
    abc1_mean_reads_per_cell: int = 0
    abc1_number_of_reads: int = 0
    abc1_number_of_reads_in_the_library: int = 0
    abc1_sequencing_saturation: float = 0.0
    abc1_valid_umi_sequences: float = 0.0
    abc1_valid_barcodes: float = 0.0


def _to_int(value: str) -> int:
    """Convert a metric value string to int (handles scientific notation)."""
    return int(float(value))


def _to_float(value: str) -> float:
    return float(value)


def load_abc_from_csv(path: str | Path) -> ABC:
    """
    Read a 10x metrics CSV and populate an ABC dataclass.

    Parameters
    ----------
    path : str or Path
        Path to the metrics CSV file.

    Returns
    -------
    ABC
        Dataclass populated with values extracted from the CSV.
    """
    rows: list[dict] = []
    with open(path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            rows.append(row)

    # ------------------------------------------------------------------ #
    # Helper: find a single metric value matching all supplied filters.    #
    # Returns None when no row matches (no KeyError, easier to debug).     #
    # ------------------------------------------------------------------ #
    def get(
        metric_name: str,
        library_type: str,
        category: str = "Cells",
        grouped_by: str | None = None,
        group_name: str | None = None,
    ) -> str | None:
        for row in rows:
            if row["Library Type"].strip() != library_type:
                continue
            if row["Category"].strip() != category:
                continue
            if row["Metric Name"].strip() != metric_name:
                continue
            if grouped_by is not None:
                if row["Grouped By"].strip() != grouped_by:
                    continue
            if group_name is not None:
                if row["Group Name"].strip() != group_name:
                    continue
            return row["Metric Value"]
        return None

    # ---- abc_* : Cells / Antibody Capture / no grouping ---- #
    abc_cells_raw = get("Cells", "Antibody Capture")
    if abc_cells_raw is None:
        raise ValueError("Required metric 'Cells' (Antibody Capture) not found in CSV.")

    kwargs: dict = {
        "abc_cells": _to_int(abc_cells_raw),
    }

    def assign_float(field_name: str, metric_name: str, lib_type: str,
                     category: str = "Cells", grouped_by=None, group_name=None):
        val = get(metric_name, lib_type, category, grouped_by, group_name)
        if val is not None:
            kwargs[field_name] = _to_float(val)

    def assign_int(field_name: str, metric_name: str, lib_type: str,
                   category: str = "Cells", grouped_by=None, group_name=None):
        val = get(metric_name, lib_type, category, grouped_by, group_name)
        if val is not None:
            kwargs[field_name] = _to_int(val)

    # abc_* metrics  (Category=Cells, Library Type=Antibody Capture)
    assign_float("abc_fraction_antibody_reads",           "Fraction antibody reads",           "Antibody Capture")
    assign_int(  "abc_mean_antibody_reads_usable_per_cell","Mean antibody reads usable per cell","Antibody Capture")
    assign_int(  "abc_median_umi_counts_per_cell",         "Median UMI counts per cell",         "Antibody Capture")
    assign_int(  "abc_number_of_reads_in_cells",           "Number of reads in cells",           "Antibody Capture")

    # gex_* metrics  (Category=Cells, Library Type=Gene Expression)
    assign_int(  "gex_cells",                     "Cells",                    "Gene Expression")
    assign_int(  "gex_median_umi_counts_per_cell", "Median UMI counts per cell","Gene Expression")
    assign_int(  "gex_median_genes_per_cell",      "Median genes per cell",    "Gene Expression")
    assign_int(  "gex_total_genes_detected",       "Total genes detected",     "Gene Expression")

    # abc1_* metrics (Category=Library, Library Type=Antibody Capture, Group Name=ABC_1)
    LIB = "Antibody Capture"
    GN  = "ABC_1"
    GB  = "Physical library ID"
    CAT = "Library"

    assign_float("abc1_antibody_reads_in_cells",                     "Antibody reads in cells",                    LIB, CAT, GB, GN)
    assign_int(  "abc1_cells",                                        "Cells",                                       LIB, CAT, GB, GN)
    assign_float("abc1_fraction_antibody_reads",                      "Fraction antibody reads",                    LIB, CAT, GB, GN)
    assign_float("abc1_fraction_antibody_reads_in_aggregate_barcodes","Fraction antibody reads in aggregate barcodes", LIB, CAT, GB, GN)
    assign_float("abc1_fraction_antibody_reads_usable",               "Fraction antibody reads usable",             LIB, CAT, GB, GN)
    assign_int(  "abc1_mean_reads_per_cell",                          "Mean reads per cell",                        LIB, CAT, GB, GN)
    assign_int(  "abc1_number_of_reads",                              "Number of reads",                            LIB, CAT, GB, GN)
    assign_int(  "abc1_number_of_reads_in_the_library",               "Number of reads in the library",             LIB, CAT, GB, GN)
    assign_float("abc1_sequencing_saturation",                        "Sequencing saturation",                      LIB, CAT, GB, GN)
    assign_float("abc1_valid_umi_sequences",                          "Valid UMI Sequences",                        LIB, CAT, GB, GN)
    assign_float("abc1_valid_barcodes",                               "Valid barcodes",                             LIB, CAT, GB, GN)

    return ABC(**kwargs)


