# BRCA1 Sequence Analysis — Project Report

## Aim
To retrieve a human BRCA1 reference transcript and perform introductory nucleotide-level sequence analysis using Python and Biopython.

## Reference
- Accession: `NM_007294.4`
- Record: *Homo sapiens* BRCA1 transcript variant 1, mRNA
- Source: [NCBI Nucleotide](https://www.ncbi.nlm.nih.gov/nuccore/NM_007294.4)

## Methods
1. Retrieve the GenBank record from NCBI Entrez.
2. Inspect the record description and annotated features.
3. Calculate sequence length, nucleotide counts, and GC percentage.
4. Transcribe the nucleotide sequence to RNA.
5. Extract the annotated CDS and translate that CDS rather than translating the full mRNA.
6. Plot GC percentage across overlapping sequence windows.
7. Compare the selected BRCA1, TP53, and INS transcript records by length and GC percentage.

## Interpretation
Sequence length and GC percentage are descriptive properties. GC percentage alone does not measure gene stability, protein function, cancer risk, or pathogenicity. Comparisons are meaningful only when the accession versions and record types are stated consistently.

## Existing recorded observations
The original repository report records a BRCA1 transcript length of 7,088 nucleotides and GC content of 41.77%. These are historical values from the existing analysis output and should be regenerated from the exact accession version before being treated as a fresh run result.

The original notebook translated the complete mRNA record directly. That is not a validated protein translation: the revised workflow extracts the annotated CDS feature and translates that coding sequence.

## Limitations
- This is an introductory sequence-analysis project, not a clinical variant interpretation tool.
- It does not identify pathogenic variants or estimate individual cancer risk.
- The gene comparison is limited to basic sequence length and GC composition.
- NCBI access requires a valid contact email and internet access.

## Reproducibility
Install dependencies using `python -m pip install -r requirements.txt`. Run the notebooks from the repository root. Reusable calculations are in `src/sequence_analysis.py`, with basic tests in `tests/test_sequence_analysis.py`.
