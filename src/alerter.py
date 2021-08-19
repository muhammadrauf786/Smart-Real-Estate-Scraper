"""
Day 040 - Smart Real Estate Scraper
src/alerter.py

CLI entry point. Loops over listing URLs and prints matching properties.
"""

import sys
import asyncio
import argparse
from pathlib import Path

from .scraper import fetch_real_estate_text
from .property_scorer import PropertyScorer

async def async_main():
    parser = argparse.ArgumentParser(description="Smart Real Estate Scraper")
    parser.add_argument("urls", nargs="+", help="Property listing URLs to analyze.")
    parser.add_argument("--criteria", "-c", type=Path, default=Path("criteria.json"), help="Path to criteria.json.")
    
    args = parser.parse_args()
    
    scorer = PropertyScorer(args.criteria)
    
    for url in args.urls:
        print(f"\n🕷️ Crawling: {url}...")
        web_text = await fetch_real_estate_text(url)
        
        if not web_text:
            print("  ❌ Failed to retrieve listing content.")
            continue
            
        print("  🧠 Analyzing listing and computing match score...")
        analysis = scorer.analyze_and_score(web_text)
        
        score = analysis.get("match_score", 0)
        hoa = analysis.get("hoa_fees")
        built = analysis.get("year_built")
        flags = analysis.get("red_flags", [])
        
        print(f"   Match Score: {score}%")
        print(f"   HOA Fees: {hoa} | Year Built: {built}")
        if flags:
            print(f"   🚩 Red Flags: {', '.join(flags)}")
            
        if score >= 80:
            print("   🌟 EXCELLENT MATCH! Adding to shortlist.")
            
def main():
    asyncio.run(async_main())

if __name__ == "__main__":
    main()
