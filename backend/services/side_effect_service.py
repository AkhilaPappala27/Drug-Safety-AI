import logging
from difflib import get_close_matches
from collections import Counter

from utils.file_loader import dataset_loader

logger = logging.getLogger(__name__)


class SideEffectService:

    def __init__(self):

        logger.info("Initializing Side Effect Service...")

        self.side_effects_df = dataset_loader.load_side_effects_dataset()

        self.drug_index = {}
        self.drug_names = set()

        self._build_index()

        logger.info("Side Effect Service Ready.")

    # ---------------------------------------------------------
    # Build Index
    # ---------------------------------------------------------

    def _build_index(self):

        logger.info("Building Side Effect Index...")

        for _, row in self.side_effects_df.iterrows():

            drug = str(row["drug_name"]).strip().lower()

            self.drug_names.add(drug)

            if drug not in self.drug_index:
                self.drug_index[drug] = []

            self.drug_index[drug].append(row.to_dict())

        logger.info(
            f"Indexed {len(self.drug_index)} unique drugs."
        )

    # ---------------------------------------------------------
    # Exact Search
    # ---------------------------------------------------------

    def exact_search(self, drug):

        return self.drug_index.get(drug.lower())

    # ---------------------------------------------------------
    # Partial Search
    # ---------------------------------------------------------

    def partial_search(self, drug):

        drug = drug.lower()

        for name in self.drug_index:

            if drug in name:
                return self.drug_index[name]

        return None

    # ---------------------------------------------------------
    # Fuzzy Search
    # ---------------------------------------------------------

    def fuzzy_search(self, drug):

        match = get_close_matches(
            drug.lower(),
            list(self.drug_names),
            n=1,
            cutoff=0.80
        )

        if match:
            return self.drug_index[match[0]]

        return None

    # ---------------------------------------------------------
    # Master Search
    # ---------------------------------------------------------

    def search(self, drug):

        result = self.exact_search(drug)

        if result:
            return result, "exact"

        result = self.partial_search(drug)

        if result:
            return result, "partial"

        result = self.fuzzy_search(drug)

        if result:
            return result, "fuzzy"

        return None, None

    # ---------------------------------------------------------
    # Public Method
    # ---------------------------------------------------------

    def get_side_effects(self, drug):

        records, match_type = self.search(drug)

        if not records:

            return {
                "found": False,
                "message": "No side effect information found."
            }

        side_effect_counter = Counter()
        severity_counter = Counter()
        outcome_counter = Counter()

        for record in records:

            side_effect_counter.update(
                [record["side_effect"]]
            )

            severity_counter.update(
                [record["severity"]]
            )

            outcome_counter.update(
                [record["outcome"]]
            )

        common_side_effects = [
            {
                "side_effect": effect,
                "count": count
            }
            for effect, count in side_effect_counter.most_common(10)
        ]

        return {

            "found": True,

            "match_type": match_type,

            "drug": drug,

            "total_reports": len(records),

            "common_side_effects": common_side_effects,

            "severity_distribution":
                dict(severity_counter),

            "outcome_distribution":
                dict(outcome_counter)

        }


side_effect_service = SideEffectService()