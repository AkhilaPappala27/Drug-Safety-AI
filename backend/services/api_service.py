import requests
import logging

logger = logging.getLogger(__name__)


class APIService:

    def __init__(self):
        self.rxnav_url = "https://rxnav.nlm.nih.gov/REST"
        self.rapid_api_url = ""
        self.rapid_api_key = ""
        self.rapid_api_host = ""

    # ----------------------------------------------------
    # RxNav Placeholder
    # ----------------------------------------------------

    def search_rxnav(self, drug1, drug2):

        logger.info(
            f"RxNav lookup requested for {drug1} and {drug2}"
        )

        # Will implement later

        return None

    # ----------------------------------------------------
    # RapidAPI Placeholder
    # ----------------------------------------------------

    def search_rapidapi(self, drug1, drug2):

        logger.info(
            f"RapidAPI lookup requested for {drug1} and {drug2}"
        )

        # Will implement later

        return None

    # ----------------------------------------------------
    # Fallback Search
    # ----------------------------------------------------

    def search(self, drug1, drug2):

        result = self.search_rxnav(drug1, drug2)

        if result:
            return result

        result = self.search_rapidapi(drug1, drug2)

        return result


api_service = APIService()