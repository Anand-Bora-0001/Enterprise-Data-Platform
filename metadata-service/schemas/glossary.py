from typing import Optional, List
from pydantic import BaseModel

class GlossaryCategoryBase(BaseModel):
    name: str
    description: Optional[str] = None

class GlossaryCategoryCreate(GlossaryCategoryBase):
    pass

class GlossaryCategory(GlossaryCategoryBase):
    id: int
    class Config:
        from_attributes = True

class GlossaryTermBase(BaseModel):
    name: str
    definition: str
    category_id: Optional[int] = None
    owner_id: int
    status: str = "Draft"

class GlossaryTermCreate(GlossaryTermBase):
    pass

class GlossaryTerm(GlossaryTermBase):
    id: int
    category: Optional[GlossaryCategory] = None
    class Config:
        from_attributes = True
