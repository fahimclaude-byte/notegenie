"""
seed.py  --  Load sample notes into NoteGenie
=============================================
Run this ONCE to fill the app with 3 example notes so you have something to
show immediately (great for a demo / exam).

Run:  python seed.py
"""

import database

SAMPLE_NOTES = [
    {
        "title": "Photosynthesis Basics",
        "content": (
            "Photosynthesis is the process by which green plants, algae, and some "
            "bacteria convert light energy into chemical energy. It happens mainly "
            "in the chloroplasts, using the green pigment chlorophyll. The overall "
            "reaction takes carbon dioxide and water and, using sunlight, produces "
            "glucose and oxygen. There are two main stages: the light-dependent "
            "reactions (which capture light and produce ATP and NADPH) and the "
            "Calvin cycle (which uses that energy to build glucose). Photosynthesis "
            "is the foundation of most food chains on Earth."
        ),
        "tags": "biology, plants, energy",
    },
    {
        "title": "Python Data Types",
        "content": (
            "Python has several built-in data types. Numbers include int (whole "
            "numbers) and float (decimals). Strings (str) store text and are written "
            "in quotes. Booleans (bool) are either True or False. Lists are ordered, "
            "changeable collections written in square brackets. Tuples are like lists "
            "but cannot be changed (immutable). Dictionaries store key-value pairs in "
            "curly braces and are great for lookups. Sets store unique, unordered "
            "items. Choosing the right data type makes your code clearer and faster."
        ),
        "tags": "python, programming, basics",
    },
    {
        "title": "Newton's Three Laws of Motion",
        "content": (
            "Newton's first law (inertia) says an object stays at rest or keeps "
            "moving at a constant velocity unless acted on by a net force. The second "
            "law states that force equals mass times acceleration (F = m * a), so a "
            "bigger force or a smaller mass gives more acceleration. The third law "
            "says that for every action there is an equal and opposite reaction. "
            "Together these laws describe how objects move and form the basis of "
            "classical mechanics."
        ),
        "tags": "physics, motion, mechanics",
    },
]


def run():
    database.init_db()
    for note in SAMPLE_NOTES:
        database.create_note(
            title=note["title"], content=note["content"], tags=note["tags"]
        )
    print(f"Added {len(SAMPLE_NOTES)} sample notes. Now run:  python app.py")


if __name__ == "__main__":
    run()
