from collections import Counter
from Bio import Entrez, SeqIO
from Bio.SeqUtils import gc_fraction


def fetch_reference(accession, email):
    if not email or "@" not in email:
        raise ValueError("Set a valid contact email before requesting NCBI data.")

    Entrez.email = email
    with Entrez.efetch(
        db="nucleotide",
        id=accession,
        rettype="gb",
        retmode="text",
    ) as handle:
        return SeqIO.read(handle, "genbank")


def sequence_summary(sequence):
    sequence = str(sequence).upper()
    if not sequence:
        raise ValueError("Sequence cannot be empty.")

    counts = Counter(sequence)
    length = len(sequence)
    bases = "ATGC"
    composition = {
        base: {
            "count": counts.get(base, 0),
            "percent": counts.get(base, 0) / length * 100,
        }
        for base in bases
    }

    return {
        "length": length,
        "gc_percent": gc_fraction(sequence) * 100,
        "composition": composition,
    }


def extract_cds(record):
    cds_features = [feature for feature in record.features if feature.type == "CDS"]
    if not cds_features:
        raise ValueError(f"No annotated CDS found in {record.id}.")

    feature = cds_features[0]
    cds = feature.extract(record.seq)
    protein = cds.translate(to_stop=True)
    return cds, protein
