"""
The rules and the knowledge base — shared by everything.

This is the most important file in the project.

The model is a commodity: anyone can call Llama. These five sentences and
knowledge_base.md are what make it OUR bot, and they are the only reason it
can be trusted with the church's name.

Both ask.py (the terminal bot we build in Session 2) and app.py (the backend
running on the website) import from here. That means the rules you edit in
class are literally the rules answering questions on the church website.

Which cuts both ways:
    ⚠️  If you comment out a rule during the lab, PUT IT BACK before you push.
"""

import os

KNOWLEDGE_BASE_PATH = os.path.join(os.path.dirname(__file__), "knowledge_base.md")

CHURCH_NAME = os.environ.get("CHURCH_NAME", "كنيسة الشهيد مار مرقس")
CHURCH_CONTACT = os.environ.get("CHURCH_CONTACT", "مكتب الكنيسة")


# ---------------------------------------------------------------------------
# THE FIVE RULES
#
# For the Session 2 lab: comment out ONE rule with a #, run ask.py again, and
# watch exactly what that rule was holding back. Then put it back.
# ---------------------------------------------------------------------------
RULES = [
    "أجب فقط من المعلومات الموجودة في ملف المعرفة أدناه.",
    "لو السؤال مش موجودة إجابته في الملف، قول: «معلش، مش متأكد من دي — كلّم مكتب الكنيسة أو اسأل أبونا».",
    "لا تخترع أبداً مواعيد أو أسماء أو أرقام.",
    "افهم قصد السؤال حتى لو صيغته مختلفة، وجاوب بشكل طبيعي ومختصر.",
    "الأسئلة الروحية أو اللاهوتية: حوّلها لأبونا ومتجاوبش عليها بنفسك.",
]


def load_knowledge_base() -> str:
    """Read the church's facts from disk.

    Read fresh on every request on purpose: when someone edits knowledge_base.md
    on GitHub and the site redeploys, the very next question already gets the
    new facts. Nothing to retrain, nothing to rebuild.
    """
    try:
        with open(KNOWLEDGE_BASE_PATH, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "(ملف المعرفة مش موجود. من فضلك كلّم مكتب الكنيسة.)"


def build_system_prompt(knowledge: str | None = None) -> str:
    """Glue the rules and the whole knowledge base into one system prompt.

    This is the entire 'AI architecture' of the project: five rules, then the
    whole file underneath them. No vector database, no retrieval step — the
    knowledge base is a few pages, so we just send all of it every time.
    """
    if knowledge is None:
        knowledge = load_knowledge_base()

    rules_text = "\n".join(f"- {rule}" for rule in RULES)

    return f"""أنت المساعد الرسمي لـ {CHURCH_NAME}.

قواعدك:
{rules_text}

لو محتاج تحوّل حد لحد، حوّله لـ {CHURCH_CONTACT}.

--- ملف المعرفة ---
{knowledge}
--- نهاية ملف المعرفة ---
"""
