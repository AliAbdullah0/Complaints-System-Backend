from fastapi import APIRouter,HTTPException
from pydantic import BaseModel
from collections import Counter
from prisma_client import prisma

route = APIRouter(prefix="/api/analysis",tags=["analysis"])

class SuggestRequest(BaseModel):
    description:str
    
@route.post("/suggest-category")
async def suggestCategory(req:SuggestRequest):
    categories = await prisma.category.find_many()
    descWords = set(req.description.lower().split())
    
    best,bestScore = None,0
    for cat in categories:
        catWords = cat.name.lower().split()
        score = sum(1 for w in catWords if w in descWords)
        if score > bestScore:
            best,bestScore = cat,score
    return {
            "category": best.name if best else "Other",
            "categoryId": best.id if best else None,
            "confidence": bestScore / len(best.name.split()) if best else 0
    }
        
@route.get("/keywords")
async def getKeywords():
    complaints = await prisma.complaint.find_many()
    wordCounts = Counter()
    for c in complaints:
        for word in c.description.lower().split():
            clean = word.strip(".,!?:;'\"()[]{}")
            if len(clean) > 2:
                wordCounts[clean] += 1
    return [{"word":w,"count":n} for w,n in wordCounts.most_common(20)]

@route.get("/similar/{id}")
async def getSimilar(id: int):
    complaints = await prisma.complaint.find_many()
    target = next((c for c in complaints if c.id == id), None)
    if not target:
        raise HTTPException(status_code=404, detail="Complaint not found")

    target_words = set(target.description.lower().split())

    scored = []
    for c in complaints:
        if c.id == id:
            continue  # skip itself
        overlap = len(target_words & set(c.description.lower().split()))
        if overlap > 0:
            scored.append({"id": c.id, "subject": c.subject, "score": overlap})

    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:5]