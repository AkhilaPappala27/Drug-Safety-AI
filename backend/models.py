from pydantic import BaseModel
from typing import List


class DrugRequest(BaseModel):
    drugs: List[str]