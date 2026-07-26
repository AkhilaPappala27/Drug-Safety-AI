from fastapi import APIRouter

from models import (
    InteractionRequest,
    DrugInfoRequest,
    SideEffectRequest,
    PrescriptionRequest
)

from services.interaction_service import interaction_service
from services.drug_info_service import drug_info_service
from services.side_effect_service import side_effect_service
from services.prescription_service import prescription_service

router = APIRouter()


# ---------------------------------------------------------
# Health Check
# ---------------------------------------------------------

@router.get("/")
def home():
    return {
        "status": "success",
        "message": "DrugSafetyAI Backend Running"
    }


# ---------------------------------------------------------
# Drug Information
# ---------------------------------------------------------

@router.post("/drug-info")
def get_drug_information(request: DrugInfoRequest):

    return drug_info_service.get_drug_info(
        request.drug_name
    )


# ---------------------------------------------------------
# Drug Interaction
# ---------------------------------------------------------

@router.post("/interaction")
def check_interaction(request: InteractionRequest):

    return interaction_service.check_interaction(
        request.drug1,
        request.drug2
    )


# ---------------------------------------------------------
# Side Effects
# ---------------------------------------------------------

@router.post("/side-effects")
def get_side_effects(request: SideEffectRequest):

    return side_effect_service.get_side_effects(
        request.drug_name
    )


# ---------------------------------------------------------
# Prescription Analysis
# ---------------------------------------------------------

@router.post("/prescription")
def analyze_prescription(request: PrescriptionRequest):

    return prescription_service.analyze_prescription(
        request.medicines
    )