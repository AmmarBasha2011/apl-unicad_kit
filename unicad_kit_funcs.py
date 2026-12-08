"""مولّد تلقائياً — مكتبة unicad_kit لـ APL.

مكتبة KitCli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية KitCli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

UNICAD_KIT_FUNCS = {
    "كيت_كلي_انتظار_ريسيرتش_موت_انتظار_ريسيرتش_موت": "KitCli.WaitResearchMut.WaitResearchMut",
    "كيت_كلي_بدء_ريسيرتش_بدء_ريسيرتش": "KitCli.StartResearch.StartResearch",
    "كيت_كلي_ديتيكت_فيريفي_كان_ناتيف_فيريفي": "KitCli.DetectVerify.CanNativeVerify",
    "كيت_كلي_راوت_سيجنال_موت_راوت_سيجنال_موت": "KitCli.RouteSignalMut.RouteSignalMut",
    "كيت_كلي_ريسيرتش_ارجس_ريسيرتش_ارجس": "KitCli.ResearchArgs.ResearchArgs",
    "كيت_كلي_ريسيرتش_سكريبت_ريسيرتش_سكريبت": "KitCli.ResearchScript.ResearchScript",
    "كيت_كلي_ريسيرتش_سكريبت_هل_بروجرام": "KitCli.ResearchScript.IsProgramme",
    "كيت_كلي_ريسيرتش_سيجنالس_ريسيرتش_سيجنالس": "KitCli.ResearchSignals.ResearchSignals",
    "كيت_كلي_سيليكت_سيجنالس_سيليكت_سيجنالس": "KitCli.SelectSignals.SelectSignals",
    "كيت_كلي_شغّل_ريسيرتش_شغّل_ريسيرتش": "KitCli.RunResearch.RunResearch",
    "كيت_كلي_فوروارد_سيجنال_فوروارد_سيجنال": "KitCli.ForwardSignal.ForwardSignal",
    "كيت_كلي_كان_نوافذ_إيقاف_كان_نوافذ_إيقاف": "KitCli.CanWindowsStop.CanWindowsStop",
    "كيت_كلي_كومبار_شورتكوت_كومبار_شورتكوت": "KitCli.CompareShortcut.CompareShortcut",
    "كيت_كلي_كومباريسون_باتيرن_بيك_باتيرن": "KitCli.ComparisonPattern.PickPattern",
    "كيت_كلي_كومباريسون_سيديكار_هل_سيديكار": "KitCli.ComparisonSidecar.IsSidecar",
    "كيت_كلي_مين_ينتري_مين_ينتري": "KitCli.MainEntry.MainEntry",
    "كيت_كلي_ناتيف_وركير_ناتيف_وركير": "KitCli.NativeWorker.NativeWorker",
    "كيت_كلي_يكسيت_ريسيرتش_يكسيت_ريسيرتش": "KitCli.ExitResearch.ExitResearch",
}

UNICAD_KIT_CONSTS = {
    "كيت_كلي_سيليكت_سيجنالس_سيجتستب": "KitCli.SelectSignals.SIGTSTP",
    "كيت_كلي_سيليكت_سيجنالس_سيجتيرم": "KitCli.SelectSignals.SIGTERM",
    "كيت_كلي_سيليكت_سيجنالس_سيجكونت": "KitCli.SelectSignals.SIGCONT",
    "كيت_كلي_سيليكت_سيجنالس_سيجكويت": "KitCli.SelectSignals.SIGQUIT",
    "كيت_كلي_سيليكت_سيجنالس_سيجوسر1": "KitCli.SelectSignals.SIGUSR1",
    "كيت_كلي_سيليكت_سيجنالس_سيجوسر2": "KitCli.SelectSignals.SIGUSR2",
    "كيت_كلي_سيليكت_سيجنالس_سيجينت": "KitCli.SelectSignals.SIGINT",
    "كيت_كلي_سيليكت_سيجنالس_سيغوب": "KitCli.SelectSignals.SIGHUP",
    "كيت_كلي_فوروارد_سيجنال_سيجتستب": "KitCli.ForwardSignal.SIGTSTP",
    "كيت_كلي_فوروارد_سيجنال_سيجستوب": "KitCli.ForwardSignal.SIGSTOP",
    "كيت_كلي_يكسيت_ريسيرتش_SIG_DFL": "KitCli.ExitResearch.SIG_DFL",
}

IMPORT_MODULES = ['KitCli', 'KitCli.CanWindowsStop', 'KitCli.CompareShortcut', 'KitCli.ComparisonPattern', 'KitCli.ComparisonSidecar', 'KitCli.DetectVerify', 'KitCli.ExitResearch', 'KitCli.ForwardSignal', 'KitCli.MainEntry', 'KitCli.NativeWorker', 'KitCli.ResearchArgs', 'KitCli.ResearchScript', 'KitCli.ResearchSignals', 'KitCli.RouteSignalMut', 'KitCli.RunResearch', 'KitCli.SelectSignals', 'KitCli.StartResearch', 'KitCli.WaitResearchMut']
IMPORT_CHECK = r"(?<![\w.])(?:KitCli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

UNICAD_KIT_HELP = [
    "# unicad_kit - مكتبة KitCli للغة APL",
]

_UNICAD_KIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _unicad_kit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in UNICAD_KIT_CONSTS:
        return UNICAD_KIT_CONSTS[word]
    if word in UNICAD_KIT_FUNCS:
        return UNICAD_KIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def UNICAD_KIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _UNICAD_KIT_TOKEN.sub(_unicad_kit_replace, text)
