from fastapi import APIRouter, HTTPException
from config_db import word_collection
from app.models.words_model import WordModel, UpdateWordModel, wordDescriptionModel, DeleteLineModel
from typing import List
from bson import ObjectId

router = APIRouter()

@router.post("/add-word")
async def add_word(word: WordModel):
    word_dict = word.dict()
    result = word_collection.insert_one(word_dict)
    return {"message": "Word added successfully", "word_id": str(result.inserted_id)}

@router.get("/get-words")
async def get_words():
    words = []
    for word in word_collection.find():
        word['_id'] = str(word['_id'])
        if 'lines' not in word:
            word['lines'] = []
        words.append(word)
    return words

@router.put("/update-word/{word_id}")
async def update_word(word_id: str, word: UpdateWordModel):
    update_data = {k: v for k, v in word.dict().items() if v is not None}
    result = word_collection.update_one({"_id": ObjectId(word_id)}, {"$set": update_data})
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Word not found")
    return {"message": "Word updated successfully"}

@router.delete("/delete-word/{word_id}")
async def delete_word(word_id: str):
    result = word_collection.delete_one({"_id": ObjectId(word_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Word not found")
    return {"message": "Word deleted successfully"}

@router.post("/add-line")
async def add_line(description_data: wordDescriptionModel):
    """Add a line to word's lines array"""
    result = word_collection.update_one(
        {"_id": ObjectId(description_data.word_id)},
        {"$push": {"lines": description_data.description}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Word not found")
    return {"message": "Line added successfully"}

@router.delete("/delete-line")
async def delete_line(line_data: DeleteLineModel):
    """Delete a specific line from word's lines array"""
    result = word_collection.update_one(
        {"_id": ObjectId(line_data.word_id)},
        {"$pull": {"lines": line_data.line_text}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Word not found")
    return {"message": "Line deleted successfully"}

@router.delete("/delete-line-by-index/{word_id}/{line_index}")
async def delete_line_by_index(word_id: str, line_index: int):
    """Delete a line by its index position"""
    # First get the word
    word = word_collection.find_one({"_id": ObjectId(word_id)})
    if not word:
        raise HTTPException(status_code=404, detail="Word not found")
    
    # Check if lines exist and index is valid
    if 'lines' not in word or line_index >= len(word['lines']) or line_index < 0:
        raise HTTPException(status_code=400, detail="Invalid line index")
    
    # Remove the line at the specific index
    word['lines'].pop(line_index)
    
    # Update the document
    result = word_collection.update_one(
        {"_id": ObjectId(word_id)},
        {"$set": {"lines": word['lines']}}
    )
    
    return {"message": "Line deleted successfully"}