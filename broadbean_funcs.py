"""مولّد تلقائياً — مكتبة broadbean لـ APL.

مكتبة broadbean للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية broadbean، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BROADBEAN_FUNCS = {
    "برودبين_برودبين_بولس_اتومس": "broadbean.broadbean.PulseAtoms",
    "برودبين_برودبين_بولس_اتومس_ارب_فونك": "broadbean.broadbean.PulseAtoms.arb_func",
    "برودبين_برودبين_بولس_اتومس_جاوسيان": "broadbean.broadbean.PulseAtoms.gaussian",
    "برودبين_برودبين_بولس_اتومس_جاوسيان_سموث_كوتوف": "broadbean.broadbean.PulseAtoms.gaussian_smooth_cutoff",
    "برودبين_برودبين_بولس_اتومس_رامب": "broadbean.broadbean.PulseAtoms.ramp",
    "برودبين_برودبين_بولس_اتومس_سين": "broadbean.broadbean.PulseAtoms.sine",
    "برودبين_برودبين_بولس_اتومس_ويتونتيل": "broadbean.broadbean.PulseAtoms.waituntil",
    "برودبين_برودبين_ماركيد_فور_ديليتيون": "broadbean.broadbean.marked_for_deletion",
    "برودبين_بلوتينج_بلوتير": "broadbean.plotting.plotter",
    "برودبين_بلوتينج_جلب_SI_سكالينج_اند_بريفيكس": "broadbean.plotting.getSIScalingAndPrefix",
    "برودبين_بلويبرينت_بلوي_برينت": "broadbean.blueprint.BluePrint",
    "برودبين_بلويبرينت_بلوي_برينت_أدرج_سيجمينت": "broadbean.blueprint.BluePrint.insertSegment",
    "برودبين_بلويبرينت_بلوي_برينت_احذف_سيجمينت": "broadbean.blueprint.BluePrint.removeSegment",
    "برودبين_بلويبرينت_بلوي_برينت_احذف_سيجمينت_ماركير": "broadbean.blueprint.BluePrint.removeSegmentMarker",
    "برودبين_بلويبرينت_بلوي_برينت_اكتب_إلى_جسون": "broadbean.blueprint.BluePrint.write_to_json",
    "برودبين_بلويبرينت_بلوي_برينت_انسخ": "broadbean.blueprint.BluePrint.copy",
    "برودبين_بلويبرينت_بلوي_برينت_بلويبرينت_فروم_ديسكريبتيون": "broadbean.blueprint.BluePrint.blueprint_from_description",
    "برودبين_بلويبرينت_بلوي_برينت_تشانج_ارج": "broadbean.blueprint.BluePrint.changeArg",
    "برودبين_بلويبرينت_بلوي_برينت_تشانج_دوراتيون": "broadbean.blueprint.BluePrint.changeDuration",
    "برودبين_بلويبرينت_بلوي_برينت_شو_برينت": "broadbean.blueprint.BluePrint.showPrint",
    "برودبين_بلويبرينت_بلوي_برينت_ضبط_SR": "broadbean.blueprint.BluePrint.setSR",
    "برودبين_بلويبرينت_بلوي_برينت_ضبط_سيجمينت_ماركير": "broadbean.blueprint.BluePrint.setSegmentMarker",
    "برودبين_بلويبرينت_بلوي_برينت_ينيت_فروم_جسون": "broadbean.blueprint.BluePrint.init_from_json",
    "برودبين_بلويبرينت_سيجمينت_دوراتيون_خطأ": "broadbean.blueprint.SegmentDurationError",
    "برودبين_تسلسل_تسلسل": "broadbean.sequence.Sequence",
    "برودبين_تسلسل_تسلسل_أضف_سوب_تسلسل": "broadbean.sequence.Sequence.addSubSequence",
    "برودبين_تسلسل_تسلسل_أضف_يليمينت": "broadbean.sequence.Sequence.addElement",
    "برودبين_تسلسل_تسلسل_اكتب_إلى_جسون": "broadbean.sequence.Sequence.write_to_json",
    "برودبين_تسلسل_تسلسل_انسخ": "broadbean.sequence.Sequence.copy",
    "برودبين_تسلسل_تسلسل_اوتبوت_فور_AWG_ملف": "broadbean.sequence.Sequence.outputForAWGFile",
    "برودبين_تسلسل_تسلسل_اوتبوت_فور_SEQX_ملف": "broadbean.sequence.Sequence.outputForSEQXFile",
    "برودبين_تسلسل_تسلسل_اوتبوت_فور_SEQX_ملف_ويث_أعلام": "broadbean.sequence.Sequence.outputForSEQXFileWithFlags",
    "برودبين_تسلسل_تسلسل_تسلسل_فروم_ديسكريبتيون": "broadbean.sequence.Sequence.sequence_from_description",
    "برودبين_تسلسل_تسلسل_تشيك_كونسيستينسي": "broadbean.sequence.Sequence.checkConsistency",
    "برودبين_تسلسل_تسلسل_ضبط_SR": "broadbean.sequence.Sequence.setSR",
    "برودبين_تسلسل_تسلسل_ضبط_تسلسل_سيتينجس": "broadbean.sequence.Sequence.setSequenceSettings",
    "برودبين_تسلسل_تسلسل_ضبط_تشانيل_امبليتود": "broadbean.sequence.Sequence.setChannelAmplitude",
    "برودبين_تسلسل_تسلسل_ضبط_تشانيل_تأخير": "broadbean.sequence.Sequence.setChannelDelay",
    "برودبين_تسلسل_تسلسل_ضبط_تشانيل_صفّي_كومبينساتيون": "broadbean.sequence.Sequence.setChannelFilterCompensation",
    "برودبين_تسلسل_تسلسل_ضبط_تشانيل_فولتاج_مدى": "broadbean.sequence.Sequence.setChannelVoltageRange",
    "برودبين_تسلسل_تسلسل_ضبط_تشانيل_وفسيت": "broadbean.sequence.Sequence.setChannelOffset",
    "برودبين_تسلسل_تسلسل_ضبط_سيكوينسينج_تريجير_انتظار": "broadbean.sequence.Sequence.setSequencingTriggerWait",
    "برودبين_تسلسل_تسلسل_ضبط_سيكوينسينج_جوتو": "broadbean.sequence.Sequence.setSequencingGoto",
    "برودبين_تسلسل_تسلسل_ضبط_سيكوينسينج_رقم_من_ريبيتيتيونس": "broadbean.sequence.Sequence.setSequencingNumberOfRepetitions",
    "برودبين_تسلسل_تسلسل_ضبط_سيكوينسينج_يفينت_جومب_تارجيت": "broadbean.sequence.Sequence.setSequencingEventJumpTarget",
    "برودبين_تسلسل_تسلسل_ضبط_سيكوينسينج_يفينت_ينبوت": "broadbean.sequence.Sequence.setSequencingEventInput",
    "برودبين_تسلسل_تسلسل_فورج": "broadbean.sequence.Sequence.forge",
    "برودبين_تسلسل_تسلسل_كومباتيبيليتي_خطأ": "broadbean.sequence.SequenceCompatibilityError",
    "برودبين_تسلسل_تسلسل_كونسيستينسي_خطأ": "broadbean.sequence.SequenceConsistencyError",
    "برودبين_تسلسل_تسلسل_يليمينت": "broadbean.sequence.Sequence.element",
    "برودبين_تسلسل_تسلسل_ينيت_فروم_جسون": "broadbean.sequence.Sequence.init_from_json",
    "برودبين_تسلسل_سبيسيفيكاتيون_ينكونسيستينسي_خطأ": "broadbean.sequence.SpecificationInconsistencyError",
    "برودبين_تسلسل_سيكوينسينج_خطأ": "broadbean.sequence.SequencingError",
    "برودبين_تسلسل_ينفاليد_فورجيد_تسلسل_خطأ": "broadbean.sequence.InvalidForgedSequenceError",
    "برودبين_تولس_كرر_اند_فاري_تسلسل": "broadbean.tools.repeatAndVarySequence",
    "برودبين_تولس_ماك_فارينج_تسلسل": "broadbean.tools.makeVaryingSequence",
    "برودبين_تولس_ماك_لينيرلي_فارينج_تسلسل": "broadbean.tools.makeLinearlyVaryingSequence",
    "برودبين_ريباسو_ابلي_RC_صفّي": "broadbean.ripasso.applyRCFilter",
    "برودبين_ريباسو_ابلي_كوستوم_ترانسفير_فونكتيون": "broadbean.ripasso.applyCustomTransferFunction",
    "برودبين_ريباسو_ابلي_ينفيرس_RC_صفّي": "broadbean.ripasso.applyInverseRCFilter",
    "برودبين_ريباسو_ميسينج_فريكوينسيس_خطأ": "broadbean.ripasso.MissingFrequenciesError",
    "برودبين_يليمينت_يليمينت": "broadbean.element.Element",
    "برودبين_يليمينت_يليمينت_أضف_أعلام": "broadbean.element.Element.addFlags",
    "برودبين_يليمينت_يليمينت_أضف_اري": "broadbean.element.Element.addArray",
    "برودبين_يليمينت_يليمينت_أضف_بلوي_برينت": "broadbean.element.Element.addBluePrint",
    "برودبين_يليمينت_يليمينت_اكتب_إلى_جسون": "broadbean.element.Element.write_to_json",
    "برودبين_يليمينت_يليمينت_انسخ": "broadbean.element.Element.copy",
    "برودبين_يليمينت_يليمينت_تشانج_ارج": "broadbean.element.Element.changeArg",
    "برودبين_يليمينت_يليمينت_تشانج_دوراتيون": "broadbean.element.Element.changeDuration",
    "برودبين_يليمينت_يليمينت_جلب_اريس": "broadbean.element.Element.getArrays",
    "برودبين_يليمينت_يليمينت_دوراتيون_خطأ": "broadbean.element.ElementDurationError",
    "برودبين_يليمينت_يليمينت_فاليدات_دوراتيونس": "broadbean.element.Element.validateDurations",
    "برودبين_يليمينت_يليمينت_يليمينت_فروم_ديسكريبتيون": "broadbean.element.Element.element_from_description",
    "برودبين_يليمينت_يليمينت_ينيت_فروم_جسون": "broadbean.element.Element.init_from_json",
}

BROADBEAN_CONSTS = {
}

IMPORT_MODULES = ['broadbean', 'broadbean.blueprint', 'broadbean.broadbean', 'broadbean.element', 'broadbean.plotting', 'broadbean.ripasso', 'broadbean.sequence', 'broadbean.tools']
IMPORT_CHECK = r"(?<![\w.])(?:broadbean)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BROADBEAN_HELP = [
    "# broadbean - مكتبة broadbean للغة APL",
]

_BROADBEAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _broadbean_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BROADBEAN_CONSTS:
        return BROADBEAN_CONSTS[word]
    if word in BROADBEAN_FUNCS:
        return BROADBEAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BROADBEAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BROADBEAN_TOKEN.sub(_broadbean_replace, text)
