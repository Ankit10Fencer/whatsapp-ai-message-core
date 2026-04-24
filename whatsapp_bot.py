import asyncio
from playwright.async_api import async_playwright, Page
import message
import sys
# === Configuration ===
  # e.g. "Alice"; None means reply to all contacts

# Time to wait for QR scan / initial load (seconds)
INITIAL_WAIT_SECONDS = 20

async def wait_for_whatsapp_ready(page: Page):
    # Wait until the search input is visible, which indicates WhatsApp Web is loaded.
    await page.wait_for_selector("input[data-tab='3']", timeout=60000)



async def main():
    async with async_playwright() as pw:
        browser = await pw.chromium.launch(channel="msedge")
        context = await browser.new_context()
        page = await context.new_page()

        await page.goto("https://web.whatsapp.com")
        print("Please scan the QR code in WhatsApp Web if prompted...")
        
        await asyncio.sleep(INITIAL_WAIT_SECONDS)
		
        canvas = await page.query_selector('canvas')
		
        await canvas.screenshot( path= sys.argv[1] )
        
        await wait_for_whatsapp_ready(page)
        print("WhatsApp Web is ready. Monitoring for unread messages...")

        try:
            while True:
        
                await message.process_incoming_messages(page,sys.argv[2])
                await asyncio.sleep(5)
        except KeyboardInterrupt:
            print("Stopping bot...")
        finally:
            await context.close()
            await browser.close()



def start_async_loop(coroutine):
    # Create a new event loop and set it as the current one for this thread
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    # Run the coroutine until it completes
    loop.run_until_complete(coroutine)
    loop.close()


if __name__ == "__main__":
    asyncio.run(main())
