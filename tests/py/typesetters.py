"""The shared typesetters of scripts/typesetting, imported for the test_*
files about them."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from typesetting import job_hunting, report

__all__ = ["job_hunting", "report"]
