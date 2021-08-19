"""
Day 040 - Smart Real Estate Scraper
src/scraper.py

Uses Playwright to render JavaScript maps/listings and cleans HTML to text.
"""

import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup

async def fetch_real_estate_text(url: str, delay: float = 3.0) -> str:
    """Launches Playwright, scrolls slightly, waits, and extracts cleaned text."""
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        # Custom mobile/desktop headers to minimize anti-bot triggers
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36",
            viewport={"width": 1280, "height": 800}
        )
        page = await context.new_page()
        
        try:
            print(f"🌐 Navigating to property listing: {url}...")
            await page.goto(url, wait_until="load", timeout=15000)
            
            # Simple scroll simulation to trigger lazy loading
            await page.evaluate("window.scrollTo(0, document.body.scrollHeight / 3);")
            await asyncio.sleep(delay)
            
            html = await page.content()
        except Exception as e:
            print(f"⚠️ Playwright navigation failed: {e}")
            html = ""
        finally:
            await browser.close()
            
    if not html:
        return ""
        
    soup = BeautifulSoup(html, "html.parser")
    for s in soup(["script", "style", "nav", "footer", "header", "iframe"]):
        s.decompose()
        
    return soup.get_text(separator="\n").strip()
