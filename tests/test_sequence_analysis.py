import unittest
from Bio.Seq import Seq

from src.sequence_analysis import sequence_summary, extract_cds


class SequenceAnalysisTests(unittest.TestCase):
    def test_sequence_summary(self):
        result = sequence_summary("AAGCGC")
        self.assertEqual(result["length"], 6)
        self.assertAlmostEqual(result["gc_percent"], 66.6666667, places=5)
        self.assertEqual(result["composition"]["A"]["count"], 2)

    def test_empty_sequence_rejected(self):
        with self.assertRaises(ValueError):
            sequence_summary("")

    def test_extract_annotated_cds(self):
        from Bio.SeqFeature import SeqFeature, FeatureLocation
        from Bio.SeqRecord import SeqRecord

        record = SeqRecord(Seq("ATGGCTTAA"), id="test")
        record.features = [
            SeqFeature(FeatureLocation(0, 9), type="CDS")
        ]
        cds, protein = extract_cds(record)
        self.assertEqual(str(cds), "ATGGCTTAA")
        self.assertEqual(str(protein), "MA")

    def test_missing_cds_rejected(self):
        from Bio.SeqRecord import SeqRecord

        record = SeqRecord(Seq("ATGGCTTAA"), id="test")
        with self.assertRaises(ValueError):
            extract_cds(record)


if __name__ == "__main__":
    unittest.main()
