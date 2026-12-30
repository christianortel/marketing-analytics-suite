"""Check the sample data contract without touching the local dashboard files."""

import sqlite3
import subprocess
import sys
import tempfile
import unittest
from contextlib import closing
from pathlib import Path

import pandas as pd


GENERATOR = Path(__file__).resolve().parents[1] / "data_gen.py"
KEY = ["date", "campaign_id"]


def generate(directory):
    subprocess.run([sys.executable, str(GENERATOR)], cwd=directory, check=True)
    csv = pd.read_csv(directory / "marketing_data_raw.csv")
    with closing(sqlite3.connect(directory / "marketing.db")) as db:
        table = pd.read_sql_query("SELECT * FROM marketing_performance", db)
    return csv, table


class SampleDataTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(temp.cleanup)
        cls.directory = Path(temp.name)
        cls.csv, cls.table = generate(cls.directory)

    def test_every_campaign_has_one_row_per_day_in_q1(self):
        days = pd.date_range("2025-01-01", "2025-03-31").strftime("%Y-%m-%d")
        campaigns = [f"CMP-{number:03d}" for number in range(1, 8)]
        expected = [(day, campaign) for day in days for campaign in campaigns]
        self.assertCountEqual(self.table[KEY].itertuples(index=False, name=None), expected)

    def test_csv_matches_sqlite(self):
        pd.testing.assert_frame_equal(
            self.csv.sort_values(KEY).reset_index(drop=True),
            self.table.sort_values(KEY).reset_index(drop=True),
            check_exact=True,
        )

    def test_funnel_and_amounts_are_valid(self):
        data = self.table
        self.assertFalse(data.isna().any().any())
        self.assertTrue((data["conversions"] >= 0).all())
        self.assertTrue((data["conversions"] <= data["clicks"]).all())
        self.assertTrue((data["clicks"] <= data["impressions"]).all())
        self.assertTrue((data[["spend", "revenue"]] >= 0).all().all())

    def test_rerun_replaces_both_outputs(self):
        # Mark a stale campaign so this also catches a generator that skips writes.
        with closing(sqlite3.connect(self.directory / "marketing.db")) as db:
            db.execute("UPDATE marketing_performance SET campaign_id = 'STALE'")
            db.commit()
        self.csv.assign(campaign_id="STALE").to_csv(
            self.directory / "marketing_data_raw.csv", index=False
        )
        csv, table = generate(self.directory)
        for output in (csv, table):
            self.assertEqual(len(output), 630)
            self.assertNotIn("STALE", output["campaign_id"].values)
