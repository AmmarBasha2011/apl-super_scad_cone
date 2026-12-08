"""مولّد تلقائياً — مكتبة super_scad_cone لـ APL.

مكتبة super_scad_cone للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية super_scad_cone، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SUPER_SCAD_CONE_FUNCS = {
    "سوبير_سكاد_كون_سموث_سيليندير_سموث_سيليندير": "super_scad_cone.SmoothCylinder.SmoothCylinder",
    "سوبير_سكاد_كون_سموث_سيليندير_سموث_سيليندير_بويلد": "super_scad_cone.SmoothCylinder.SmoothCylinder.build",
    "سوبير_سكاد_كون_سموث_سيليندير_سموث_سيليندير_ريل_فن": "super_scad_cone.SmoothCylinder.SmoothCylinder.real_fn",
    "سوبير_سكاد_كون_سموث_كون_سموث_كون": "super_scad_cone.SmoothCone.SmoothCone",
    "سوبير_سكاد_كون_سموث_كون_سموث_كون_بويلد": "super_scad_cone.SmoothCone.SmoothCone.build",
    "سوبير_سكاد_كون_سموث_كون_سموث_كون_ريل_فن": "super_scad_cone.SmoothCone.SmoothCone.real_fn",
}

SUPER_SCAD_CONE_CONSTS = {
}

IMPORT_MODULES = ['super_scad_cone', 'super_scad_cone.SmoothCone', 'super_scad_cone.SmoothCylinder']
IMPORT_CHECK = r"(?<![\w.])(?:super_scad_cone)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SUPER_SCAD_CONE_HELP = [
    "# super_scad_cone - مكتبة super_scad_cone للغة APL",
]

_SUPER_SCAD_CONE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _super_scad_cone_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SUPER_SCAD_CONE_CONSTS:
        return SUPER_SCAD_CONE_CONSTS[word]
    if word in SUPER_SCAD_CONE_FUNCS:
        return SUPER_SCAD_CONE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SUPER_SCAD_CONE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SUPER_SCAD_CONE_TOKEN.sub(_super_scad_cone_replace, text)
