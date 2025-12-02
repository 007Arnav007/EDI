# backend/phase1_input_understanding/nlp/intent_classifier.py
from typing import Dict

def NLPClassifier(prompt: str) -> Dict:
    """
    Placeholder intent classifier.
    Returns: { intent: str, confidence: float }
    """
    lower = prompt.lower()
    if "sell" in lower or "buy" in lower or "ecommerce" in lower:
        return {"intent": "sales", "confidence": 0.9}
    if "education" in lower or "teach" in lower:
        return {"intent": "education", "confidence": 0.85}
    if "medical" in lower:
        return {"intent": "medical", "confidence": 0.9}
    return {"intent": "showcase", "confidence": 0.6}
 
