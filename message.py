from playwright.async_api import async_playwright, Page
import requests
import json
import openrouter_chatbot



REPLY_TEXT = "Hello! This is an automated reply."
# Set this to the exact name of the contact or group you want to auto-reply to.
async def get_unread_chat_selectors(page: Page):
    # WhatsApp marks unread chats with specific aria labels and selectors.
    # This selector may need updates if WhatsApp changes.
    # unreadchatlist = await page.query_selector_all("span[aria-label*=' unread message']")
    chat_list = await page.query_selector_all('div[aria-label="Chat list"] div')
    index = 0
    for cl in chat_list:
        if await cl.query_selector("span[aria-label*=' unread message']"):
            data = await page.query_selector_all('div[aria-label="Chat list"] div')
            return data[index]
        index+=1
        
    return None

async def get_chat_name(chat_element,i):

    name_span = await chat_element.query_selector_all("span[dir='auto']")

    if not name_span:
        return None
    return (await name_span.inner_text()).strip(), name_span

async def send_reply(page: Page, reply_text: str, train_bot: str):
    # Find the message input box and send the reply.
    # This selector is based on WhatsApp Web layout as of 2026-03.
    input_message = await page.query_selector_all('span[data-testid="selectable-text"] span')
    input_message = input_message[len(input_message)-1]

    reply_text = openrouter_chatbot.routerai(reply_text,train_bot)

    input_box = await page.wait_for_selector("div[contenteditable='true'][data-tab='10']", timeout=15000)
    await input_box.click()
    await input_box.fill(reply_text)
    # Press Enter to send
    await input_box.press("Enter")

async def process_incoming_messages(page: Page,train_bot: str):
    # Process all unread chats, reply, then return to main view.
    unread_chats = await get_unread_chat_selectors(page)
    index = 0
    if unread_chats is None:
        return
    
    print("done")
    await unread_chats.click()
    print("done32")
    await page.wait_for_timeout(2000)  # allow conversation to load

    



    await send_reply(page, REPLY_TEXT,train_bot)
    await page.wait_for_timeout(2000)
    menu = await page.query_selector_all('button[aria-label="Menu"]')
    await menu[1].click()
    button = await page.query_selector('button[aria-label="Close chat"]')
    await button.click()
    await page.wait_for_timeout(500)


