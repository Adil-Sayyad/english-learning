from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class WordModel(BaseModel):
    word: str = Field(..., description="The word to be learned")
    meaning: str = Field(..., description="The meaning of the word")
    lines: Optional[List[str]] = Field(default_factory=list, description="List of example lines")
    created_at: Optional[datetime] = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class UpdateWordModel(BaseModel):
    word: Optional[str] = Field(None, description="The word to be learned")
    meaning: Optional[str] = Field(None, description="The meaning of the word")
    lines: Optional[List[str]] = Field(None, description="List of example lines")
    updated_at: Optional[datetime] = Field(default_factory=datetime.utcnow)


class DeleteWordModel(BaseModel):
    word_id: str = Field(..., description="The ID of the word to be deleted")


class wordDescriptionModel(BaseModel):
    word_id: str = Field(..., description="The ID of the word")    
    description: str = Field(..., description="Single line description")  # Changed to single string

class DeleteLineModel(BaseModel):
    word_id: str = Field(..., description="The ID of the word")
    line_text: str = Field(..., description="The exact line text to delete")