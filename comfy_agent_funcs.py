"""مولّد تلقائياً — مكتبة comfy_agent لـ APL.

مكتبة comfy_agent للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية comfy_agent، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COMFY_AGENT_FUNCS = {
    "كومفي_اجينت_هوست_إنشاء": "comfy_agent.host.create",
    "كومفي_اجينت_هوست_اجينت_ريكوردس": "comfy_agent.host.AgentRecords",
    "كومفي_اجينت_هوست_اجينت_ريكوردس_اوتبوت": "comfy_agent.host.AgentRecords.output",
    "كومفي_اجينت_هوست_اجينت_ريكوردس_ريكورد": "comfy_agent.host.AgentRecords.record",
    "كومفي_اجينت_هوست_اجينت_هوست": "comfy_agent.host.AgentHost",
    "كومفي_اجينت_هوست_اجينت_هوست_إيقاف": "comfy_agent.host.AgentHost.stop",
    "كومفي_اجينت_هوست_اجينت_هوست_بدء": "comfy_agent.host.AgentHost.start",
    "كومفي_اجينت_هوست_اجينت_هوست_ريجيستير": "comfy_agent.host.AgentHost.register",
    "كومفي_اجينت_هوست_اجينت_هوست_ستاتوس": "comfy_agent.host.AgentHost.status",
    "كومفي_اجينت_هوست_تول_ينف": "comfy_agent.host.tool_env",
    "كومفي_اجينت_هوست_ريلي_سطر": "comfy_agent.host.relay_line",
}

COMFY_AGENT_CONSTS = {
    "كومفي_اجينت_هوست_MAX_بروكسيد_ريكويستس": "comfy_agent.host.MAX_PROXIED_REQUESTS",
    "كومفي_اجينت_هوست_MAX_بروكسيد_ويبسوكيتس": "comfy_agent.host.MAX_PROXIED_WEBSOCKETS",
    "كومفي_اجينت_هوست_MAX_ريستارتس": "comfy_agent.host.MAX_RESTARTS",
    "كومفي_اجينت_هوست_STOP_مهلة_S": "comfy_agent.host.STOP_TIMEOUT_S",
    "كومفي_اجينت_هوست_WS_MAX_MSG_SIZE": "comfy_agent.host.WS_MAX_MSG_SIZE",
    "كومفي_اجينت_هوست_ريفوسيد_CODE": "comfy_agent.host.REFUSED_CODE",
    "كومفي_اجينت_هوست_ستابل_S": "comfy_agent.host.STABLE_S",
    "كومفي_اجينت_هوست_ويتينج_يفينتس_MAX": "comfy_agent.host.WAITING_EVENTS_MAX",
    "كومفي_اجينت_هوست_ويتينج_ينتيرفال_S": "comfy_agent.host.WAITING_INTERVAL_S",
}

IMPORT_MODULES = ['comfy_agent', 'comfy_agent.host']
IMPORT_CHECK = r"(?<![\w.])(?:comfy_agent)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COMFY_AGENT_HELP = [
    "# comfy_agent - مكتبة comfy_agent للغة APL",
]

_COMFY_AGENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _comfy_agent_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COMFY_AGENT_CONSTS:
        return COMFY_AGENT_CONSTS[word]
    if word in COMFY_AGENT_FUNCS:
        return COMFY_AGENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COMFY_AGENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COMFY_AGENT_TOKEN.sub(_comfy_agent_replace, text)
