"""
config.py  --  NoteGenie settings
=================================
This is the ONLY file you must edit before running the project.

Pick ONE AI provider, paste your key, and set BASE_URL + MODEL to match.
The code works with any "OpenAI-compatible" provider:

  Provider        BASE_URL                                    MODEL
  --------        --------                                    -----
  OpenAI          https://api.openai.com/v1                   gpt-4o-mini
  DeepSeek        https://api.deepseek.com                    deepseek-chat
  Moonshot (Kimi) https://api.moonshot.cn/v1                  moonshot-v1-8k
  Zhipu (GLM)     https://open.bigmodel.cn/api/paas/v4        glm-4-flash
"""

import os

# 1) Paste your API key here (or set an environment variable named AI_API_KEY).
API_KEY = "PASTE-YOUR-API-KEY-HERE"
API_KEY = os.environ.get("AI_API_KEY", API_KEY)

# 2) Set these two lines to match your provider (see the table above).
BASE_URL = "https://api.deepseek.com"
MODEL = "deepseek-chat"
