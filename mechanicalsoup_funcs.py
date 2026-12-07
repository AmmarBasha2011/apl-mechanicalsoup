"""مولّد تلقائياً — مكتبة mechanicalsoup لـ APL.

مكتبة mechanicalsoup للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mechanicalsoup، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MECHANICALSOUP_FUNCS = {
    "ميتشانيكالساوب_بروسير_بروسير": "mechanicalsoup.browser.Browser",
    "ميتشانيكالساوب_بروسير_بروسير_أضف_ساوب": "mechanicalsoup.browser.Browser.add_soup",
    "ميتشانيكالساوب_بروسير_بروسير_أغلق": "mechanicalsoup.browser.Browser.close",
    "ميتشانيكالساوب_بروسير_بروسير_بوت": "mechanicalsoup.browser.Browser.put",
    "ميتشانيكالساوب_بروسير_بروسير_بوست": "mechanicalsoup.browser.Browser.post",
    "ميتشانيكالساوب_بروسير_بروسير_جلب": "mechanicalsoup.browser.Browser.get",
    "ميتشانيكالساوب_بروسير_بروسير_جلب_ريكويست_كوارجس": "mechanicalsoup.browser.Browser.get_request_kwargs",
    "ميتشانيكالساوب_بروسير_بروسير_جلب_كوكيجار": "mechanicalsoup.browser.Browser.get_cookiejar",
    "ميتشانيكالساوب_بروسير_بروسير_ريكويست": "mechanicalsoup.browser.Browser.request",
    "ميتشانيكالساوب_بروسير_بروسير_سوبميت": "mechanicalsoup.browser.Browser.submit",
    "ميتشانيكالساوب_بروسير_بروسير_ضبط_كوكيجار": "mechanicalsoup.browser.Browser.set_cookiejar",
    "ميتشانيكالساوب_بروسير_بروسير_ضبط_وسير_اجينت": "mechanicalsoup.browser.Browser.set_user_agent",
    "ميتشانيكالساوب_بروسير_بروسير_لاونتش_بروسير": "mechanicalsoup.browser.Browser.launch_browser",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير": "mechanicalsoup.stateful_browser.StatefulBrowser",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_ابسولوت_ورل": "mechanicalsoup.stateful_browser.StatefulBrowser.absolute_url",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_افتح": "mechanicalsoup.stateful_browser.StatefulBrowser.open",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_افتح_ريلاتيف": "mechanicalsoup.stateful_browser.StatefulBrowser.open_relative",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_افتح_فاك_باج": "mechanicalsoup.stateful_browser.StatefulBrowser.open_fake_page",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_جد_لينك": "mechanicalsoup.stateful_browser.StatefulBrowser.find_link",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_جديد_كونترول": "mechanicalsoup.stateful_browser.StatefulBrowser.new_control",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_جلب_ديبوج": "mechanicalsoup.stateful_browser.StatefulBrowser.get_debug",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_جلب_فيربوس": "mechanicalsoup.stateful_browser.StatefulBrowser.get_verbose",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_دونلود_لينك": "mechanicalsoup.stateful_browser.StatefulBrowser.download_link",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_ريفريش": "mechanicalsoup.stateful_browser.StatefulBrowser.refresh",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_سوبميت_سيليكتيد": "mechanicalsoup.stateful_browser.StatefulBrowser.submit_selected",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_سيليكت_فورم": "mechanicalsoup.stateful_browser.StatefulBrowser.select_form",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_ضبط_ديبوج": "mechanicalsoup.stateful_browser.StatefulBrowser.set_debug",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_ضبط_فيربوس": "mechanicalsoup.stateful_browser.StatefulBrowser.set_verbose",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_فولو_لينك": "mechanicalsoup.stateful_browser.StatefulBrowser.follow_link",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_قائمة_لينكس": "mechanicalsoup.stateful_browser.StatefulBrowser.list_links",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_لاونتش_بروسير": "mechanicalsoup.stateful_browser.StatefulBrowser.launch_browser",
    "ميتشانيكالساوب_ستاتيفول_بروسير_ستاتيفول_بروسير_لينكس": "mechanicalsoup.stateful_browser.StatefulBrowser.links",
    "ميتشانيكالساوب_فورم_فورم": "mechanicalsoup.form.Form",
    "ميتشانيكالساوب_فورم_فورم_برينت_سوماري": "mechanicalsoup.form.Form.print_summary",
    "ميتشانيكالساوب_فورم_فورم_تشوس_سوبميت": "mechanicalsoup.form.Form.choose_submit",
    "ميتشانيكالساوب_فورم_فورم_تشيك": "mechanicalsoup.form.Form.check",
    "ميتشانيكالساوب_فورم_فورم_جديد_كونترول": "mechanicalsoup.form.Form.new_control",
    "ميتشانيكالساوب_فورم_فورم_ضبط": "mechanicalsoup.form.Form.set",
    "ميتشانيكالساوب_فورم_فورم_ضبط_تشيكبوكس": "mechanicalsoup.form.Form.set_checkbox",
    "ميتشانيكالساوب_فورم_فورم_ضبط_تيكستاري": "mechanicalsoup.form.Form.set_textarea",
    "ميتشانيكالساوب_فورم_فورم_ضبط_راديو": "mechanicalsoup.form.Form.set_radio",
    "ميتشانيكالساوب_فورم_فورم_ضبط_سيليكت": "mechanicalsoup.form.Form.set_select",
    "ميتشانيكالساوب_فورم_فورم_ضبط_ينبوت": "mechanicalsoup.form.Form.set_input",
    "ميتشانيكالساوب_فورم_فورم_ونتشيك_كل": "mechanicalsoup.form.Form.uncheck_all",
    "ميتشانيكالساوب_فورم_ينفاليد_فورم_ميثود": "mechanicalsoup.form.InvalidFormMethod",
    "ميتشانيكالساوب_وتيلس_لينك_نوت_فاوند_خطأ": "mechanicalsoup.utils.LinkNotFoundError",
    "ميتشانيكالساوب_وتيلس_هل_مولتيبارت_ملف_وبلود": "mechanicalsoup.utils.is_multipart_file_upload",
}

MECHANICALSOUP_CONSTS = {
}

IMPORT_MODULES = ['mechanicalsoup', 'mechanicalsoup.browser', 'mechanicalsoup.form', 'mechanicalsoup.stateful_browser', 'mechanicalsoup.utils']
IMPORT_CHECK = r"(?<![\w.])(?:mechanicalsoup)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MECHANICALSOUP_HELP = [
    "# mechanicalsoup - مكتبة mechanicalsoup للغة APL",
]

_MECHANICALSOUP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mechanicalsoup_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MECHANICALSOUP_CONSTS:
        return MECHANICALSOUP_CONSTS[word]
    if word in MECHANICALSOUP_FUNCS:
        return MECHANICALSOUP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MECHANICALSOUP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MECHANICALSOUP_TOKEN.sub(_mechanicalsoup_replace, text)
