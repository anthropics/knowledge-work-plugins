"""Regression tests for read-pair sample key inference.

Run from this directory with: python -m unittest test_sample_inference -v
"""

import os
import unittest

from utils.sample_inference import extract_sample_info, match_read_pairs


class _File:
    def __init__(self, name):
        self.name = name
        self.path = os.path.join("/data", name)


def _pairs(*names):
    return match_read_pairs([_File(n) for n in names])


def _basename(path):
    return os.path.basename(path) if path else None


class SampleKeyInferenceTest(unittest.TestCase):
    def test_illumina_replicates_keep_distinct_sample_keys(self):
        pairs = _pairs(
            "WT_1_S1_R1_001.fastq.gz",
            "WT_1_S1_R2_001.fastq.gz",
            "WT_2_S2_R1_001.fastq.gz",
            "WT_2_S2_R2_001.fastq.gz",
        )
        self.assertEqual(set(pairs), {"WT_1_S1", "WT_2_S2"})
        self.assertEqual(_basename(pairs["WT_1_S1"]["r1"]), "WT_1_S1_R1_001.fastq.gz")
        self.assertEqual(_basename(pairs["WT_1_S1"]["r2"]), "WT_1_S1_R2_001.fastq.gz")
        self.assertEqual(_basename(pairs["WT_2_S2"]["r1"]), "WT_2_S2_R1_001.fastq.gz")
        self.assertEqual(_basename(pairs["WT_2_S2"]["r2"]), "WT_2_S2_R2_001.fastq.gz")

    def test_sra_named_reads_are_paired_not_single_end(self):
        pairs = _pairs("SRR1234567_1.fastq.gz", "SRR1234567_2.fastq.gz")
        self.assertEqual(set(pairs), {"SRR1234567"})
        self.assertEqual(_basename(pairs["SRR1234567"]["r1"]), "SRR1234567_1.fastq.gz")
        self.assertEqual(_basename(pairs["SRR1234567"]["r2"]), "SRR1234567_2.fastq.gz")

    def test_dot_separated_reads_are_paired(self):
        pairs = _pairs("tumor.R1.fastq.gz", "tumor.R2.fastq.gz")
        self.assertEqual(set(pairs), {"tumor"})
        self.assertEqual(_basename(pairs["tumor"]["r1"]), "tumor.R1.fastq.gz")
        self.assertEqual(_basename(pairs["tumor"]["r2"]), "tumor.R2.fastq.gz")

    def test_lane_is_still_extracted_separately(self):
        info = extract_sample_info("ctrl_S1_L002_R1_001.fastq.gz")
        self.assertEqual(info["sample"], "ctrl_S1")
        self.assertEqual(info["lane"], "L002")

    def test_patient_extraction_still_works(self):
        info = extract_sample_info("P001_tumor_R2.fq.gz")
        self.assertEqual(info["patient"], "P001")
        self.assertEqual(info["sample"], "P001_tumor")


if __name__ == "__main__":
    unittest.main()
