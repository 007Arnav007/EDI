# backend/phase1_input_understanding/nlp/prompt_parser.py
from typing import Dict, Any, List, Optional
import re

# Minimal heuristic-based parser. Replace internals with LLM calls or transformer pipelines later.
class PromptParser:
    def __init__(self):
        # lists of keywords to detect product types and features (expandable)
        self.product_keywords = {
            "shoe": ["shoe", "sneaker", "running shoe", "boot"],
            "glasses": ["glasses", "sunglasses", "eyewear"],
            "watch": ["watch", "wristwatch"],
            "car": ["car", "automobile", "sedan", "suv", "truck"],
            "medicine": ["tablet", "capsule", "medicine", "drug", "vaccine"],
            "furniture": ["chair", "table", "sofa", "desk"],
        }
        self.feature_keywords = {
            "try-on": ["try-on", "try on", "fit", "fitment"],
            "rotate": ["rotate", "spin", "360"],
            "zoom": ["zoom", "closeup", "detail"],
            "exploded_view": ["explode", "exploded view", "disassemble"],
            "highlight": ["highlight", "showcase", "spotlight"],
            "animation": ["animation", "animated", "motion"],
        }

    def _detect_product_type(self, text: str) -> (str, Optional[str]):
        txt = text.lower()
        for ptype, kws in self.product_keywords.items():
            for kw in kws:
                if kw in txt:
                    # try to get sub-type from phrase
                    return ptype, None
        # fallback: use 'generic'
        return "generic_product", None

    def _extract_features(self, text: str) -> List[str]:
        txt = text.lower()
        features = []
        for feat, kws in self.feature_keywords.items():
            for kw in kws:
                if kw in txt:
                    features.append(feat)
                    break
        return features

    def _extract_colors(self, text: str) -> List[str]:
        # very simple color extractor
        colors = []
        color_list = ["black","white","red","blue","green","yellow","orange","purple","pink","brown","gray","grey","silver","gold"]
        for c in color_list:
            if c in text.lower():
                colors.append(c)
        return colors

    def parse(self, prompt_text: str, domain: Optional[str] = None) -> Dict[str, Any]:
        """
        Returns a dict with keys:
        - product_type
        - sub_type
        - marketing_style (heuristic)
        - user_intent
        - requested_features
        - prominent_attributes_from_text
        """
        product_type, sub_type = self._detect_product_type(prompt_text)
        features = self._extract_features(prompt_text)
        colors = self._extract_colors(prompt_text)

        # heuristic marketing style
        marketing_style = "premium" if "premium" in prompt_text.lower() or "luxury" in prompt_text.lower() else "default"

        # user intent tiny heuristic
        if "sell" in prompt_text.lower() or "buy" in prompt_text.lower() or "ecommerce" in (domain or "").lower():
            user_intent = "sales_marketing"
        elif "education" in (domain or "").lower():
            user_intent = "educational_demo"
        else:
            user_intent = "showcase"

        return {
            "product_type": product_type,
            "sub_type": sub_type,
            "marketing_style": marketing_style,
            "user_intent": user_intent,
            "requested_features": features,
            "prominent_attributes_from_text": {
                "colors": colors,
                "adjectives": self._extract_adjectives(prompt_text)
            }
        }

    def _extract_adjectives(self, text: str) -> List[str]:
        # Very simple adjective extractor by regex (placeholder)
        # In production use spaCy POS-tagging
        words = re.findall(r"\b([A-Za-z\-]+)\b", text)
        # basic heuristic: words before nouns or colors as descriptors -> placeholder
        # Return first 10 tokens longer than 3 chars as "adjectives" to keep output useful
        cand = [w for w in words if len(w) > 3][:10]
        return cand
 
