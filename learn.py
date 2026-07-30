"""
Session 2 — Step 1: the six pieces of Python we actually need.

Run it with:      python learn.py

Type this out yourself rather than pasting it. The typos are part of the learning.
"""

# ---------------------------------------------------------------
# 1. VARIABLES — a labelled box that holds a value
# ---------------------------------------------------------------
church_name = "كنيسة الشهيد مار مرقس"
liturgy_hour = 7

# ---------------------------------------------------------------
# 2. f-STRINGS — dropping a value inside a sentence
#    The f before the quote is what makes {curly braces} work.
# ---------------------------------------------------------------
print(f"القداس في {church_name} الساعة {liturgy_hour}")

# ---------------------------------------------------------------
# 3. LISTS and DICTIONARIES — many things / labelled things
# ---------------------------------------------------------------
fathers = ["أبونا بيشوي", "أبونا مرقس"]
confession = {"الأحد": "بعد القداس", "الأربعاء": "٦ مساءً"}

print(f"عدد الآباء: {len(fathers)}")
print(f"الاعتراف يوم الأحد: {confession['الأحد']}")

# ---------------------------------------------------------------
# 4. FUNCTIONS — a recipe you can reuse
# ---------------------------------------------------------------
def greet(name):
    return f"أهلاً {name}!"

print(greet("يوحنا"))
print(greet("مينا"))

# ---------------------------------------------------------------
# 5. READING A FILE — this is how the bot gets the book
#
#    encoding="utf-8" is NOT optional. Leave it out on Windows and
#    every Arabic character turns into noise. See utf8_demo.py.
# ---------------------------------------------------------------
with open("knowledge_base.md", "r", encoding="utf-8") as f:
    knowledge = f.read()

print(f"عدد الحروف في ملف المعرفة: {len(knowledge)}")

# CHECKPOINT: if that number is 0 or you got a FileNotFoundError,
# you are running from the wrong folder. Fix it before moving on.

# ---------------------------------------------------------------
# 6. IMPORTS — using code other people wrote
# ---------------------------------------------------------------
import os

print(f"أنا شغال في المجلد: {os.getcwd()}")
