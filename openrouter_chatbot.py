import os
import json
import requests


OPENROUTER_API_KEY = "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"
if not OPENROUTER_API_KEY:
    raise RuntimeError('Set OPENROUTER_API_KEY environment variable before running')

API_URL = 'https://openrouter.ai/api/v1/chat/completions'
# Freeish chat models: o4-mini, gpt-4o-mini, etc. Check your OpenRouter plan.
MODEL = 'minimax/minimax-m2.5'


def query_openrouter(user_message: str, system_prompt: str) -> str:
    payload = {
        'model': MODEL,
        'messages': [
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_message}
        ],
        'max_tokens': 400,
        'temperature': 0.8,
        'top_p': 0.95
    }
    # print(payload)

    headers = {
        'Authorization': f'Bearer {OPENROUTER_API_KEY}',
        'Content-Type': 'application/json'
    }

    resp = requests.post(API_URL, headers=headers, json=payload, timeout=30)
    # print(resp)
    resp.raise_for_status()
    data = resp.json()

    # OpenRouter returns choices[0].message.content
    # return True
    return data['choices'][0]['message']['content']


def routerai(mes, train_bot):
    

    return query_openrouter(mes, train_bot)


# if __name__ == '__main__':
#     main23()
