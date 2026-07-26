import json
import logging
from pathlib import Path

import pandas as pd


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class DatasetLoader:
    """
    Loads all datasets only once and keeps them in memory.
    """

    def __init__(self):
        # backend/datasets
        self.base_path = Path(__file__).resolve().parent.parent / "datasets"

        # Dataset cache
        self.interactions_df = None
        self.management_data = None
        self.medicine_df = None
        self.drug_finder_df = None
        self.side_effects_df = None
        self.ner_df = None

    # ------------------------------------------------------------------
    # Drug Interaction Dataset (DrugBank)
    # ------------------------------------------------------------------
    def load_interactions(self):
        if self.interactions_df is None:
            path = self.base_path / "interactions" / "db_drug_interactions.csv"

            self.interactions_df = pd.read_csv(path)

            logger.info(
                f"DrugBank Interaction Dataset Loaded "
                f"({len(self.interactions_df)} records)"
            )

        return self.interactions_df

    # ------------------------------------------------------------------
    # DDI Management Dataset
    # ------------------------------------------------------------------
    def load_management(self):
        if self.management_data is None:
            path = self.base_path / "management" / "DDI 2.0.json"

            with open(path, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.management_data = data["ddi_database"]

            logger.info(
                f"DDI Management Dataset Loaded "
                f"({len(self.management_data)} records)"
            )

        return self.management_data

    # ------------------------------------------------------------------
    # Medicine Dataset (248K)
    # ------------------------------------------------------------------
    def load_medicine_dataset(self):
        if self.medicine_df is None:
            path = self.base_path / "drug_info" / "medicine_dataset.csv"

            self.medicine_df = pd.read_csv(path)

            logger.info(
                f"Medicine Dataset Loaded "
                f"({len(self.medicine_df)} records)"
            )

        return self.medicine_df

    # ------------------------------------------------------------------
    # Drug Finder Dataset (718)
    # ------------------------------------------------------------------
    def load_drug_finder_dataset(self):
        if self.drug_finder_df is None:
            path = (
                self.base_path
                / "drug_info"
                / "drug_finder_dataset.csv"
            )

            self.drug_finder_df = pd.read_csv(path)

            logger.info(
                f"Drug Finder Dataset Loaded "
                f"({len(self.drug_finder_df)} records)"
            )

        return self.drug_finder_df

    # ------------------------------------------------------------------
    # Side Effects Dataset
    # ------------------------------------------------------------------
    def load_side_effects_dataset(self):
        if self.side_effects_df is None:
            path = (
                self.base_path
                / "side_effects"
                / "drug_side_effects_100k_dataset.csv"
            )

            self.side_effects_df = pd.read_csv(path)

            logger.info(
                f"Side Effects Dataset Loaded "
                f"({len(self.side_effects_df)} records)"
            )

        return self.side_effects_df

    # ------------------------------------------------------------------
    # Medical NER Dataset
    # ------------------------------------------------------------------
    def load_ner_dataset(self):
        if self.ner_df is None:
            path = (
                self.base_path
                / "ner"
                / "medical_ner_grandmaster_v1.csv"
            )

            self.ner_df = pd.read_csv(path)

            logger.info(
                f"Medical NER Dataset Loaded "
                f"({len(self.ner_df)} records)"
            )

        return self.ner_df

    # ------------------------------------------------------------------
    # Load Everything
    # ------------------------------------------------------------------
    def load_all(self):
        self.load_interactions()
        self.load_management()
        self.load_medicine_dataset()
        self.load_drug_finder_dataset()
        self.load_side_effects_dataset()
        self.load_ner_dataset()

        logger.info("All datasets loaded successfully.")

    # ------------------------------------------------------------------
    # Clear Cache (Useful During Development)
    # ------------------------------------------------------------------
    def clear_cache(self):
        self.interactions_df = None
        self.management_data = None
        self.medicine_df = None
        self.drug_finder_df = None
        self.side_effects_df = None
        self.ner_df = None

        logger.info("Dataset cache cleared.")


# Global Loader Instance
dataset_loader = DatasetLoader()