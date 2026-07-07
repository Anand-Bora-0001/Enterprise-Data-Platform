import asyncio
from playwright.async_api import async_playwright
import time

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        
        # Give Vite dev server a moment to be fully ready
        await asyncio.sleep(5)
        
        print("Loading localhost...")
        await page.goto("http://localhost:5173/")
        await asyncio.sleep(5)
        content = await page.content()
        print("Page HTML:", content[:500])
        
        await page.screenshot(path="docs/screenshots/executive_dashboard.png", full_page=True)
        
        print("Taking Catalog screenshot...")
        await page.goto("http://localhost:5173/catalog")
        await asyncio.sleep(2)
        await page.screenshot(path="docs/screenshots/data_catalog.png", full_page=True)
        
        print("Taking Glossary screenshot...")
        await page.goto("http://localhost:5173/glossary")
        await asyncio.sleep(2)
        await page.screenshot(path="docs/screenshots/business_glossary.png", full_page=True)
        
        print("Taking Quality screenshot...")
        await page.goto("http://localhost:5173/quality")
        await asyncio.sleep(2)
        await page.screenshot(path="docs/screenshots/data_quality.png", full_page=True)
        
        print("Taking Lineage screenshot...")
        await page.goto("http://localhost:5173/lineage")
        await asyncio.sleep(2)
        await page.screenshot(path="docs/screenshots/data_lineage.png", full_page=True)
        
        await browser.close()
        print("All screenshots generated successfully.")

asyncio.run(main())
