import logging
from difflib import get_close_matches

from utils.file_loader import dataset_loader

logger = logging.getLogger(__name__)


class DrugSearchService:

    def __init__(self):

        logger.info("Initializing Drug Search Service...")

        self.medicine_df = dataset_loader.load_medicine_dataset()
        self.finder_df = dataset_loader.load_drug_finder_dataset()

        self.medicine_index = {}
        self.finder_index = {}

        self.all_drugs = set()

        self._build_indexes()

        logger.info("Drug Search Service Ready.")

    # ---------------------------------------------------
    # Build Indexes
    # ---------------------------------------------------

    def _build_indexes(self):

        # Medicine Dataset
        for _, row in self.medicine_df.iterrows():

            name = str(row["name"]).strip().lower()

            self.medicine_index[name] = row.to_dict()

            self.all_drugs.add(name)

        # Drug Finder Dataset
        for _, row in self.finder_df.iterrows():

            name = str(row["Generic Name"]).strip().lower()

            self.finder_index[name] = row.to_dict()

            self.all_drugs.add(name)

    # ---------------------------------------------------
    # Exact Search
    # ---------------------------------------------------

    def exact_search(self, drug):

        drug = drug.lower().strip()

        return (
            self.medicine_index.get(drug),
            self.finder_index.get(drug),
            "exact"
        )

    # ---------------------------------------------------
    # Partial Search
    # ---------------------------------------------------

    def partial_search(self, drug):

        drug = drug.lower().strip()

        medicine = None
        finder = None

        for key in self.medicine_index:

            if drug in key:

                medicine = self.medicine_index[key]
                break

        for key in self.finder_index:

            if drug in key:

                finder = self.finder_index[key]
                break

        if medicine or finder:

            return medicine, finder, "partial"

        return None, None, None

    # ---------------------------------------------------
    # Fuzzy Search
    # ---------------------------------------------------

    def fuzzy_search(self, drug):

        match = get_close_matches(
            drug.lower(),
            list(self.all_drugs),
            n=1,
            cutoff=0.80
        )

        if not match:

            return None, None, None

        matched = match[0]

        return (
            self.medicine_index.get(matched),
            self.finder_index.get(matched),
            "fuzzy"
        )

    # ---------------------------------------------------
    # Master Search
    # ---------------------------------------------------

    def search(self, drug):

        medicine, finder, method = self.exact_search(drug)

        if medicine or finder:
            return medicine, finder, method

        medicine, finder, method = self.partial_search(drug)

        if medicine or finder:
            return medicine, finder, method

        medicine, finder, method = self.fuzzy_search(drug)

        return medicine, finder, method


drug_search_service = DrugSearchService()