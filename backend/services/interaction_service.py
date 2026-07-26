import logging
from difflib import get_close_matches

from utils.file_loader import dataset_loader
from services.api_service import api_service

logger = logging.getLogger(__name__)


class InteractionService:

    def __init__(self):

        logger.info("Initializing Interaction Service...")

        self.interactions_df = dataset_loader.load_interactions()
        self.management_data = dataset_loader.load_management()

        self.interaction_index = {}
        self.management_index = {}
        self.drug_names = set()

        self._build_interaction_index()
        self._build_management_index()

        logger.info("Interaction Service Ready.")

    # ---------------------------------------------------------
    # Build DrugBank Index
    # ---------------------------------------------------------

    def _build_interaction_index(self):

        logger.info("Building DrugBank Interaction Index...")

        for _, row in self.interactions_df.iterrows():

            drug1 = str(row["Drug 1"]).strip().lower()
            drug2 = str(row["Drug 2"]).strip().lower()

            description = row["Interaction Description"]

            key = tuple(sorted([drug1, drug2]))

            self.interaction_index[key] = description

            self.drug_names.add(drug1)
            self.drug_names.add(drug2)

        logger.info(
            f"Indexed {len(self.interaction_index)} interactions."
        )

    # ---------------------------------------------------------
    # Build DDI Management Index
    # ---------------------------------------------------------

    def _build_management_index(self):

        logger.info("Building DDI Management Index...")

        for item in self.management_data:

            drug1 = item["drug_a"].strip().lower()
            drug2 = item["drug_b"].strip().lower()

            key = tuple(sorted([drug1, drug2]))

            self.management_index[key] = item

        logger.info(
            f"Indexed {len(self.management_index)} management records."
        )

    # ---------------------------------------------------------
    # Normalize
    # ---------------------------------------------------------

    def normalize(self, drug):

        return drug.strip().lower()

    # ---------------------------------------------------------
    # Fuzzy Matching
    # ---------------------------------------------------------

    def suggest_drug(self, drug):

        match = get_close_matches(
            drug.lower(),
            list(self.drug_names),
            n=1,
            cutoff=0.80
        )

        if match:
            return match[0]

        return None

    # ---------------------------------------------------------
    # Search Interaction
    # ---------------------------------------------------------

    def check_interaction(self, drug1, drug2):

        drug1 = self.normalize(drug1)
        drug2 = self.normalize(drug2)

        key = tuple(sorted([drug1, drug2]))

        # ----------------------------
        # Local DrugBank Lookup
        # ----------------------------

        if key in self.interaction_index:

            response = {
                "found": True,
                "source": "DrugBank Dataset",
                "drug_1": drug1.title(),
                "drug_2": drug2.title(),
                "interaction": self.interaction_index[key]
            }

            # ----------------------------
            # Add DDI Management
            # ----------------------------

            if key in self.management_index:

                management = self.management_index[key]

                response.update({

                    "severity":
                        management.get("severity"),

                    "mechanism":
                        management.get("mechanism"),

                    "clinical_effect":
                        management.get("clinical_effect"),

                    "safer_alternative":
                        management.get("safer_alternative"),

                    "clinical_management":
                        management.get("clinical_management"),

                    "reference":
                        management.get("reference")

                })

            return response

        # ----------------------------
        # Fuzzy Search
        # ----------------------------

        suggestion1 = self.suggest_drug(drug1)
        suggestion2 = self.suggest_drug(drug2)

        if suggestion1 or suggestion2:

            return {

                "found": False,

                "message":
                    "Interaction not found. Did you mean these drugs?",

                "suggestions": {

                    "drug1": suggestion1,

                    "drug2": suggestion2

                }

            }

        # ----------------------------
        # API Fallback
        # ----------------------------

        logger.info("Searching external API...")

        api_result = api_service.search(drug1, drug2)

        if api_result:

            return api_result

        # ----------------------------
        # Nothing Found
        # ----------------------------

        return {

            "found": False,

            "message":
                "No interaction information available."

        }


interaction_service = InteractionService()