from flask import Flask, render_template, redirect, url_for, request
import asyncio
from playwright.async_api import async_playwright, Page
import message
import threading
import os
import random


app = Flask(__name__,static_url_path='/static')
INITIAL_WAIT_SECONDS = 20

@app.route('/')
def index():
    return render_template('index.html')

name_image = "screenshot"+str(random.randint(0,99999999)+random.randint(0,99999999))+".png"

@app.route('/start', methods=['POST'])
def start():
    
    # Keep backwards-compatible route if needed.
    return redirect(url_for('working'))

@app.route('/working', methods=['POST'])
async def working():
    train_bot = request.form.get('train_bot')
    thread = threading.Thread(target=run_back, args=(train_bot,))
    thread.start()
    return render_template('working.html',image=name_image)

def run_back(train_bot):
    
    os.system("python whatsapp_bot.py "+'static/'+name_image + " "+train_bot)


if __name__ == '__main__':
    app.run()
