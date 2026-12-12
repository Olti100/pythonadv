from typing import Optional

from pydantic import BaseModel

class RecipeBase(BaseModel):
    name:str
    description:Optional
    ingredients:str
    instructions:str
    cuisine:str
    difficulty:str
    category_id:Optional

class RecipeCreate(RecipeBase):
    pass


class Recipe(RecipeBase):
    id:int