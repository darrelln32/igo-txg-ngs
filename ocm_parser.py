"""
Parse a 10x Genomics OCM metrics CSV into the OCM dataclass.

CSV structure:
  - Rows with Category="Cells", Grouped By=NaN   → gex_* fields
  - Rows with Category="Library", Grouped By="Fastq ID"          → summed/averaged for gex_q30_* / gex_number_of_reads
  - Rows with Category="Library", Grouped By="Physical library ID", Group Name="GEX_1" → gex1_* fields
"""

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass
class OCM:
    # --- gex (Cells / Gene Expression aggregate) ---
    gex_cells: int = 0
    gex_confidently_mapped_antisense: float = 0.0
    gex_confidently_mapped_reads_in_cells: float = 0.0
    gex_confidently_mapped_to_exonic_regions: float = 0.0
    gex_confidently_mapped_to_genome: float = 0.0
    gex_confidently_mapped_to_intergenic_regions: float = 0.0
    gex_confidently_mapped_to_intronic_regions: float = 0.0
    gex_confidently_mapped_to_transcriptome: float = 0.0
    gex_mapped_to_genome: float = 0.0
    gex_median_umi_counts_per_cell: int = 0
    gex_median_genes_per_cell: int = 0
    gex_number_of_reads_in_cells: int = 0
    gex_total_genes_detected: int = 0
    gex_number_of_reads: int = 0
    gex_q30_rna_read: float = 0.0
    gex_q30_umi: float = 0.0
    gex_q30_barcodes: float = 0.0

    # --- gex1 (Library / Physical library ID = GEX_1) ---
    gex1_cells: int = 0
    gex1_confidently_mapped_antisense: float = 0.0
    gex1_confidently_mapped_reads_in_cells: float = 0.0
    gex1_confidently_mapped_to_exonic_regions: float = 0.0
    gex1_confidently_mapped_to_genome: float = 0.0
    gex1_confidently_mapped_to_intergenic_regions: float = 0.0
    gex1_confidently_mapped_to_intronic_regions: float = 0.0
    gex1_confidently_mapped_to_transcriptome: float = 0.0
    gex1_mapped_to_genome: float = 0.0
    gex1_mean_reads_per_cell: int = 0
    gex1_number_of_reads: int = 0
    gex1_number_of_reads_in_the_library: int = 0
    gex1_sequencing_saturation: float = 0.0
    gex1_valid_umi_sequences: float = 0.0
    gex1_valid_barcodes: float = 0.0


# ---------------------------------------------------------------------------
# Metric name → OCM field mapping
# ---------------------------------------------------------------------------

# Rows where Category="Cells" and Grouped By is empty
_GEX_CELL_MAP: dict[str, str] = {
    "Cells":                                   "gex_cells",
    "Confidently mapped antisense":            "gex_confidently_mapped_antisense",
    "Confidently mapped reads in cells":       "gex_confidently_mapped_reads_in_cells",
    "Confidently mapped to exonic regions":    "gex_confidently_mapped_to_exonic_regions",
    "Confidently mapped to genome":            "gex_confidently_mapped_to_genome",
    "Confidently mapped to intergenic regions":"gex_confidently_mapped_to_intergenic_regions",
    "Confidently mapped to intronic regions":  "gex_confidently_mapped_to_intronic_regions",
    "Confidently mapped to transcriptome":     "gex_confidently_mapped_to_transcriptome",
    "Mapped to genome":                        "gex_mapped_to_genome",
    "Median UMI counts per cell":              "gex_median_umi_counts_per_cell",
    "Median genes per cell":                   "gex_median_genes_per_cell",
    "Number of reads in cells":                "gex_number_of_reads_in_cells",
    "Total genes detected":                    "gex_total_genes_detected",
}

# Rows where Category="Library", Grouped By="Fastq ID"
# Multiple Fastq IDs may exist; we sum integer fields and average float fields.
_GEX_FASTQ_MAP: dict[str, str] = {
    "Number of reads": "gex_number_of_reads",
    "Q30 RNA read":    "gex_q30_rna_read",
    "Q30 UMI":         "gex_q30_umi",
    "Q30 barcodes":    "gex_q30_barcodes",
}

# Rows where Category="Library", Grouped By="Physical library ID", Group Name="GEX_1"
_GEX1_MAP: dict[str, str] = {
    "Cells":                                   "gex1_cells",
    "Confidently mapped antisense":            "gex1_confidently_mapped_antisense",
    "Confidently mapped reads in cells":       "gex1_confidently_mapped_reads_in_cells",
    "Confidently mapped to exonic regions":    "gex1_confidently_mapped_to_exonic_regions",
    "Confidently mapped to genome":            "gex1_confidently_mapped_to_genome",
    "Confidently mapped to intergenic regions":"gex1_confidently_mapped_to_intergenic_regions",
    "Confidently mapped to intronic regions":  "gex1_confidently_mapped_to_intronic_regions",
    "Confidently mapped to transcriptome":     "gex1_confidently_mapped_to_transcriptome",
    "Mapped to genome":                        "gex1_mapped_to_genome",
    "Mean reads per cell":                     "gex1_mean_reads_per_cell",
    "Number of reads":                         "gex1_number_of_reads",
    "Number of reads in the library":          "gex1_number_of_reads_in_the_library",
    "Sequencing saturation":                   "gex1_sequencing_saturation",
    "Valid UMI Sequences":                     "gex1_valid_umi_sequences",
    "Valid barcodes":                          "gex1_valid_barcodes",
}

# Fields that should be stored as int (all others treated as float)
_INT_FIELDS = {
    "gex_cells", "gex_median_umi_counts_per_cell", "gex_median_genes_per_cell",
    "gex_number_of_reads_in_cells", "gex_total_genes_detected", "gex_number_of_reads",
    "gex1_cells", "gex1_mean_reads_per_cell", "gex1_number_of_reads",
    "gex1_number_of_reads_in_the_library",
}

# Fastq fields that should be averaged (not summed) across multiple Fastq IDs
_FASTQ_AVG_FIELDS = {"gex_q30_rna_read", "gex_q30_umi", "gex_q30_barcodes"}


def _coerce(field: str, raw: str):
    """Convert a raw string value to the appropriate Python type for *field*."""
    try:
        val = float(raw)
    except ValueError:
        return raw  # non-numeric (e.g. Sample ID); caller should skip
    return int(round(val)) if field in _INT_FIELDS else val


def parse_ocm_csv(csv_path: str | Path) -> OCM:
    """
    Read *csv_path* and return a populated :class:`OCM` instance.

    Strategy
    --------
    1. Rows where ``Grouped By`` is empty → **gex_** cell-level fields.
    2. Rows where ``Grouped By == "Fastq ID"`` → accumulate into lists,
       then sum integer fields and average float fields.
    3. Rows where ``Grouped By == "Physical library ID"``
       and ``Group Name == "GEX_1"`` → **gex1_** fields (direct assignment).
    """
    ocm = OCM()

    # Accumulators for Fastq rows (potentially multiple Fastq IDs)
    fastq_acc: dict[str, list[float]] = {f: [] for f in _GEX_FASTQ_MAP.values()}

    with open(csv_path, newline="", encoding="utf-8-sig") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            category   = (row.get("Category")            or "").strip()
            grouped_by = (row.get("Grouped By")          or "").strip()
            group_name = (row.get("Group Name")          or "").strip()
            metric     = (row.get("Metric Name")         or "").strip()
            raw_value  = (row.get("Metric Value")        or "").strip()

            # ── 1. Cell-level aggregate (gex_*) ──────────────────────────
            if category == "Cells" and not grouped_by:
                field = _GEX_CELL_MAP.get(metric)
                if field:
                    setattr(ocm, field, _coerce(field, raw_value))

            # ── 2. Fastq ID rows (gex_number_of_reads / q30_*) ───────────
            elif category == "Library" and grouped_by == "Fastq ID":
                field = _GEX_FASTQ_MAP.get(metric)
                if field:
                    try:
                        fastq_acc[field].append(float(raw_value))
                    except ValueError:
                        pass

            # ── 3. Physical library GEX_1 rows (gex1_*) ──────────────────
            elif (
                category == "Library"
                and grouped_by == "Physical library ID"
                and group_name == "GEX_1"
            ):
                field = _GEX1_MAP.get(metric)
                if field:
                    coerced = _coerce(field, raw_value)
                    if isinstance(coerced, (int, float)):
                        setattr(ocm, field, coerced)

    # Collapse Fastq accumulators
    for field, values in fastq_acc.items():
        if not values:
            continue
        if field in _FASTQ_AVG_FIELDS:
            result: float | int = sum(values) / len(values)
        else:
            result = sum(values)
        if field in _INT_FIELDS:
            result = int(round(result))
        setattr(ocm, field, result)

    return(ocm)

