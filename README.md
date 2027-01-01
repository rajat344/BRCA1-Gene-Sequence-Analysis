# BRCA1 Sequence Analysis

A Python and Biopython project exploring the human **BRCA1 reference transcript** through sequence retrieval, nucleotide composition, GC-content analysis, transcription, and comparative sequence analysis.

> **Project status:** Introductory sequence-analysis project. The current reference is an mRNA transcript, not the full genomic BRCA1 locus. The notebook now extracts the annotated CDS before translation; detailed protein interpretation is outside this project's scope.

## Overview

BRCA1 (*BRCA1 DNA repair associated*) encodes a protein involved in maintaining genome stability, including DNA-damage repair. This project uses a public NCBI reference sequence to practise reproducible, code-based analysis of a biologically important human transcript.

### Current analysis

- Retrieve a BRCA1 reference transcript from NCBI using Biopython Entrez.
- Parse the FASTA record and inspect its sequence metadata.
- Calculate sequence length and nucleotide composition.
- Calculate overall GC content.
- Transcribe the nucleotide sequence to RNA.
- Generate basic sequence visualizations.
- Compare sequence length and GC content across BRCA1, TP53, and INS reference sequences.

## Reference sequence

| Field | Value |
|---|---|
| Gene | BRCA1 |
| Organism | *Homo sapiens* |
| NCBI accession | `NM_007294.4` |
| Record type | RefSeq mRNA, transcript variant 1 |
| Reported transcript length | 7,088 nt |
| Reported GC content | 41.77% |

The reported length and GC content above are the values in the project's existing analysis report. They should be regenerated from the exact accession version when the workflow is rerun.

## Selected output

The repository currently contains a comparison plot for the three reference sequences:

![Comparison of BRCA1, TP53 and INS sequence characteristics](gene_comparison.png)

The existing comparison report records the following values:

| Reference | Reported length | Reported GC content |
|---|---:|---:|
| BRCA1 | 7,088 nt | 41.77% |
| TP53 | 2,512 nt | 53.38% |
| INS | 465 nt | 63.87% |

These values describe the particular sequences used in the original notebook. A fair comparison requires documenting the accession and record type for every sequence and using consistent sequence definitions.

## Important biological interpretation

- `NM_007294.4` is an **mRNA transcript**. Calling it the complete genomic DNA sequence of BRCA1 would be incorrect.
- GC content is a sequence-composition statistic. It does **not** establish that one gene or transcript is “more stable” than another.
- Translating an entire mRNA record is not a valid substitute for translating its annotated coding sequence (CDS). The BRCA1 notebook now extracts the annotated CDS feature before translation. A reusable CDS extraction helper is also available in `src/sequence_analysis.py`.
- A transcript-level comparison is not automatically comparable to a genomic-locus comparison. Sequence type and accession versions must be recorded.

These distinctions are important because the goal is biological accuracy, not just producing plots.

## Repository contents

```text
BRCA1-Gene-Sequence-Analysis/
├── .github/
│   └── workflows/
│       └── checks.yml
├── src/
│   ├── __init__.py
│   └── sequence_analysis.py
├── tests/
│   └── test_sequence_analysis.py
├── _BRCA1_Gene_Analysis.ipynb
├── Gene_Comparison.ipynb
├── analysis_report.md
├── requirements.txt
├── .gitignore
├── BRCA1_analysis_report.txt
├── gene_comparison_report.txt
├── gene_comparison.png
└── README.md
```

## Tools

- Python
- Biopython
- Jupyter Notebook
- Matplotlib

## Run the notebooks

Clone the repository:

```bash
git clone https://github.com/rajat344/BRCA1-Gene-Sequence-Analysis.git
cd BRCA1-Gene-Sequence-Analysis
```

Create and activate a virtual environment, then install the dependencies:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\\Scripts\\Activate.ps1
```

Install packages:

```bash
python -m pip install -r requirements.txt
python -m pip install jupyter
```

Launch Jupyter:

```bash
jupyter notebook
```

Open `_BRCA1_Gene_Analysis.ipynb` or `Gene_Comparison.ipynb` and run the cells in order.

The BRCA1 notebook uses NCBI Entrez. Before making repeated requests, configure a valid contact email in the notebook's Entrez setup cell and follow NCBI's usage guidelines.

## Code organisation and checks

Reusable sequence calculations and CDS extraction helpers are in `src/sequence_analysis.py`. Basic unit tests are in `tests/test_sequence_analysis.py`.

Install the dependencies and run the tests:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

GitHub Actions runs syntax checks and unit tests on pushes and pull requests to `main`.

The notebooks remain the primary walkthroughs for this introductory project. The helper module and tests support the notebook work without changing the project's basic scope.

## Data source

- [NCBI Nucleotide — NM_007294.4](https://www.ncbi.nlm.nih.gov/nuccore/NM_007294.4)
- [NCBI Gene — BRCA1 (672)](https://www.ncbi.nlm.nih.gov/gene/672)

## Author

**Rajat Kandpal**  
B.Tech Biotechnology — Computational Biotechnology

