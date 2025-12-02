# backend/phase1_input_understanding/nlp/keyword_extractor.py
from typing import List
import re

def extract_keywords(text: str, top_k: int = 10) -> List[str]:
    """
    Very simple keyword extractor based on token frequency.
    Replace with Sentence-BERT or transformer-based keyphrase extractor later.
    """
    tokens = re.findall(r"\w+", text.lower())
    stopwords = {"the","and","a","an","in","on","for","of","to","with","is","are"}
    freq = {}
    for t in tokens:
        if t in stopwords or len(t) < 3:
            continue
        freq[t] = freq.get(t, 0) + 1
    sorted_tokens = sorted(freq.items(), key=lambda x: x[1], reverse=True)
    return [t for t,_ in sorted_tokens[:top_k]]
 
