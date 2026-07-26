import logging

from services.drug_search_service import drug_search_service

logger = logging.getLogger(__name__)


class DrugInfoService:

    def __init__(self):
        logger.info("Drug Info Service Initialized.")

    # ---------------------------------------------------
    # Get Drug Information
    # ---------------------------------------------------

    def get_drug_info(self, drug_name):

        medicine, finder, match_type = drug_search_service.search(drug_name)

        if not medicine and not finder:

            return {
                "found": False,
                "message": "Drug not found."
            }

        response = {

            "found": True,

            "match_type": match_type,

            "drug": drug_name,

            "medicine_dataset": {},

            "drug_finder_dataset": {}

        }

        # ------------------------------------------------
        # Medicine Dataset
        # ------------------------------------------------

        if medicine:

            uses = []

            for i in range(5):

                value = medicine.get(f"use{i}")

                if value and str(value) != "nan":

                    uses.append(value)

            substitutes = []

            for i in range(5):

                value = medicine.get(f"substitute{i}")

                if value and str(value) != "nan":

                    substitutes.append(value)

            response["medicine_dataset"] = {

                "name": medicine.get("name"),

                "uses": uses,

                "substitutes": substitutes,

                "chemical_class":
                    medicine.get("Chemical Class"),

                "therapeutic_class":
                    medicine.get("Therapeutic Class"),

                "action_class":
                    medicine.get("Action Class"),

                "habit_forming":
                    medicine.get("Habit Forming")

            }

        # ------------------------------------------------
        # Drug Finder Dataset
        # ------------------------------------------------

        if finder:

            response["drug_finder_dataset"] = {

                "generic_name":
                    finder.get("Generic Name"),

                "drug_class":
                    finder.get("Drug Class"),

                "indications":
                    finder.get("Indications"),

                "dosage_form":
                    finder.get("Dosage Form"),

                "strength":
                    finder.get("Strength"),

                "route":
                    finder.get("Route of Administration"),

                "contraindications":
                    finder.get("Contraindications"),

                "pregnancy_category":
                    finder.get("Pregnancy Category"),

                "storage":
                    finder.get("Storage Conditions"),

                "availability":
                    finder.get("Availability"),

                "reference":
                    finder.get("Reference")

            }

        return response


drug_info_service = DrugInfoService()