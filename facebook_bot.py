import asyncio
from playwright.async_api import async_playwright

# Proxy Configuration
PROXY = {
    "server": "http://142.111.48.253:7030",
    "username": "oheuyprt",
    "password": "zbg10kw1259l"
}

# Target Keywords (20 Keywords for 2026)
KEYWORDS = [
    "women fitness transformation 2026", "female hourglass body workout",
    "natural weight loss coffee reviews", "how to lose belly fat fast 2026",
    "fat burning coffee results", "Java Burn real results 2026",
    "best supplement for weight loss reviews", "weight loss coffee before and after",
    "yoga for weight loss", "intermittent fasting for women",
    "gym motivation for ladies", "flat tummy tips 2026",
    "healthy metabolism coffee", "slimming coffee for women",
    "postpartum weight loss tips", "diet plan for female athletes",
    "easy home workouts for women", "organic fat burner reviews",
    "fitness lifestyle for her", "lose weight without gym 2026"
]

async def run_bot(keyword):
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, proxy=PROXY)
        context = await browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = await context.new_page()

        print(f"Searching for: {keyword}...")
        
        url = f"https://x.com/search?q={keyword}&f=live"
        
        try:
            await page.goto(url, wait_until="networkidle")
            await page.wait_for_timeout(4000) 

            handles = await page.locator('span:has-text("@")').all_inner_texts()
            unique_leads = list(set([h for h in handles if len(h) > 2]))

            with open("leads.txt", "a") as f:
                for lead in unique_leads:
                    f.write(f"{lead} (Source: {keyword})\n")
            
            print(f"Saved {len(unique_leads)} leads for: {keyword}")

        except Exception as e:
            print(f"Error with {keyword}: {e}")
        
        await browser.close()

if __name__ == "__main__":
    for word in KEYWORDS:
        asyncio.run(run_bot(word))