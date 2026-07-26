from typing import List

from pydantic import BaseModel, Field


# ---------------------------------------------------------
# Drug Interaction
# ---------------------------------------------------------

class InteractionRequest(BaseModel):
    drug1: str = Field(..., example="Warfarin")
    drug2: str = Field(..., example="Ibuprofen")


# ---------------------------------------------------------
# Drug Information
# ---------------------------------------------------------

class DrugInfoRequest(BaseModel):
    drug_name: str = Field(..., example="Paracetamol")


# ---------------------------------------------------------
# Side Effects
# ---------------------------------------------------------

class SideEffectRequest(BaseModel):
    drug_name: str = Field(..., example="Paracetamol")


# ---------------------------------------------------------
# Prescription Analysis
# ---------------------------------------------------------

class PrescriptionRequest(BaseModel):
    medicines: List[str] = Field(
        ...,
        example=[
            "Warfarin",
            "Ibuprofen",
            "Paracetamol"
        ]
    )