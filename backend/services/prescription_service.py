import logging
from itertools import combinations

from services.drug_info_service import drug_info_service
from services.interaction_service import interaction_service
from services.side_effect_service import side_effect_service

logger = logging.getLogger(__name__)


class PrescriptionService:

    def __init__(self):
        logger.info("Prescription Service Initialized.")

    # ---------------------------------------------------------
    # Analyze Prescription
    # ---------------------------------------------------------

    def analyze_prescription(self, medicines):

        """
        medicines = [
            "Warfarin",
            "Ibuprofen",
            "Paracetamol"
        ]
        """

        if not medicines:

            return {
                "success": False,
                "message": "No medicines provided."
            }

        report = {

            "success": True,

            "total_medicines": len(medicines),

            "medicines": [],

            "interactions": [],

            "summary": {}

        }

        # -----------------------------------------------------
        # Drug Information
        # -----------------------------------------------------

        logger.info("Collecting medicine information...")

        for medicine in medicines:

            drug_info = drug_info_service.get_drug_info(medicine)

            side_effects = side_effect_service.get_side_effects(medicine)

            report["medicines"].append({

                "medicine": medicine,

                "drug_information": drug_info,

                "side_effects": side_effects

            })

        # -----------------------------------------------------
        # Drug Interactions
        # -----------------------------------------------------

        logger.info("Checking drug interactions...")

        for drug1, drug2 in combinations(medicines, 2):

            interaction = interaction_service.check_interaction(

                drug1,
                drug2

            )

            if interaction.get("found"):

                report["interactions"].append(interaction)

        # -----------------------------------------------------
        # Summary
        # -----------------------------------------------------

        major = 0
        moderate = 0
        minor = 0

        for interaction in report["interactions"]:

            severity = str(
                interaction.get(
                    "severity",
                    ""
                )
            ).lower()

            if severity == "major":
                major += 1

            elif severity == "moderate":
                moderate += 1

            elif severity == "minor":
                minor += 1

        report["summary"] = {

            "interaction_count":
                len(report["interactions"]),

            "major_interactions":
                major,

            "moderate_interactions":
                moderate,

            "minor_interactions":
                minor

        }

        return report


prescription_service = PrescriptionService()