"""
Day 040 - Smart Real Estate Scraper
src/property_scorer.py

Loads criteria and calls OpenAI to extract fields and assign a score based on matches.
"""

import os
import sys
import json
import openai
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class PropertyScorer:
    def __init__(self, criteria_path: Path):
        self.criteria_path = criteria_path
        self.criteria = {}
        self._load_criteria()
        
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            print("Error: OPENAI_API_KEY not set.")
            sys.exit(1)
        self.client = openai.OpenAI(api_key=key)

    def _load_criteria(self):
        if not self.criteria_path.exists():
            default_criteria = {
                "max_hoa": 150.0,
                "min_year_built": 2000,
                "must_have_yard": True,
                "quiet_neighborhood": True
            }
            self.criteria_path.write_text(json.dumps(default_criteria, indent=2), encoding="utf-8")
            print(f"Created default criteria.json: {self.criteria_path}")
            
        self.criteria = json.loads(self.criteria_path.read_text(encoding="utf-8"))

    def analyze_and_score(self, page_text: str) -> dict:
        """Asks OpenAI to extract key metadata and calculate a match percentage."""
        # Truncate content
        max_chars = 12000
        if len(page_text) > max_chars:
            page_text = page_text[:max_chars] + "\n...[TRUNCATED]"
            
        system_prompt = (
            "You are a Real Estate Investment Analyst. Read the property details and analyze them.\n"
            f"Compare findings against these criteria:\n{json.dumps(self.criteria, indent=2)}\n\n"
            "Return a JSON object with exactly these fields:\n"
            "  'hoa_fees': float/null\n"
            "  'year_built': integer/null\n"
            "  'has_yard': boolean\n"
            "  'is_quiet': boolean\n"
            "  'red_flags': array of strings (e.g. 'Fixer-upper', 'Busy road')\n"
            "  'match_score': integer (0 to 100 representing suitability score)"
        )
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": page_text}
                ],
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content.strip())
        except Exception as e:
            print(f"⚠️ OpenAI analysis failed: {e}")
            return {"hoa_fees": None, "year_built": None, "has_yard": False, "is_quiet": False, "red_flags": [], "match_score": 0}
