from fastapi import APIRouter

from models import DrugRequest
from interaction import check_drug_interactions

router = APIRouter()


@router.post("/check-interaction")
def check_interaction(request: DrugRequest):
    """
    Check interactions between multiple drugs.
    """
    result = check_drug_interactions(request.drugs)

    return result