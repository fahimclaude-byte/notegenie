"""
test_ai.py  --  Check your AI key works before the exam
=======================================================
Run this BEFORE your demo to make sure your API key, BASE_URL, and MODEL in
config.py are correct. If you see a real summary printed, you are ready.

Run:  python test_ai.py
"""

import ai_helper

sample = (
    "The water cycle describes how water moves between the oceans, the air, "
    "and the land through evaporation, condensation, and precipitation."
)

print("Testing your AI connection...\n")
result = ai_helper.generate_summary(sample)
print("AI replied:\n")
print(result)

if result.startswith("[AI error"):
    print("\n>> Something is wrong. Check API_KEY, BASE_URL, and MODEL in config.py.")
else:
    print("\n>> Success! Your AI connection works. You are ready to run app.py.")
