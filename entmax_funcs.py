"""مولّد تلقائياً — مكتبة entmax لـ APL.

مكتبة entmax للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية entmax، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ENTMAX_FUNCS = {
    "ينتماكس_اكتيفاتيونس_سبارسيماكس": "entmax.activations.Sparsemax",
    "ينتماكس_اكتيفاتيونس_سبارسيماكس_2": "entmax.activations.sparsemax",
    "ينتماكس_اكتيفاتيونس_سبارسيماكس_فوروارد": "entmax.activations.Sparsemax.forward",
    "ينتماكس_اكتيفاتيونس_سبارسيماكس_فونكتيون": "entmax.activations.SparsemaxFunction",
    "ينتماكس_اكتيفاتيونس_سبارسيماكس_فونكتيون_باكوارد": "entmax.activations.SparsemaxFunction.backward",
    "ينتماكس_اكتيفاتيونس_سبارسيماكس_فونكتيون_فوروارد": "entmax.activations.SparsemaxFunction.forward",
    "ينتماكس_اكتيفاتيونس_ينتماكس_15": "entmax.activations.Entmax15",
    "ينتماكس_اكتيفاتيونس_ينتماكس_15_2": "entmax.activations.entmax15",
    "ينتماكس_اكتيفاتيونس_ينتماكس_15_فوروارد": "entmax.activations.Entmax15.forward",
    "ينتماكس_اكتيفاتيونس_ينتماكس_15_فونكتيون": "entmax.activations.Entmax15Function",
    "ينتماكس_اكتيفاتيونس_ينتماكس_15_فونكتيون_باكوارد": "entmax.activations.Entmax15Function.backward",
    "ينتماكس_اكتيفاتيونس_ينتماكس_15_فونكتيون_فوروارد": "entmax.activations.Entmax15Function.forward",
    "ينتماكس_تيست_توبك_تيست_سبارسيماكس_توبك": "entmax.test_topk.test_sparsemax_topk",
    "ينتماكس_تيست_توبك_تيست_مابينج": "entmax.test_topk.test_mapping",
    "ينتماكس_تيست_توبك_تيست_ينتماكس_توبك": "entmax.test_topk.test_entmax_topk",
    "ينتماكس_تيست_روت_فيندينج_تيست_اربيتراري_ديمينسيون": "entmax.test_root_finding.test_arbitrary_dimension",
    "ينتماكس_تيست_روت_فيندينج_تيست_اربيتراري_ديمينسيون_جراد": "entmax.test_root_finding.test_arbitrary_dimension_grad",
    "ينتماكس_تيست_روت_فيندينج_تيست_بودجيت": "entmax.test_root_finding.test_budget",
    "ينتماكس_تيست_روت_فيندينج_تيست_بودجيت_جراد": "entmax.test_root_finding.test_budget_grad",
    "ينتماكس_تيست_روت_فيندينج_تيست_بودجيت_جراد_مولتيبل_ك": "entmax.test_root_finding.test_budget_grad_multiple_k",
    "ينتماكس_تيست_روت_فيندينج_تيست_سبارسيماكس": "entmax.test_root_finding.test_sparsemax",
    "ينتماكس_تيست_روت_فيندينج_تيست_سبارسيماكس_جراد": "entmax.test_root_finding.test_sparsemax_grad",
    "ينتماكس_تيست_روت_فيندينج_تيست_نورماكس": "entmax.test_root_finding.test_normmax",
    "ينتماكس_تيست_روت_فيندينج_تيست_نورماكس_جراد": "entmax.test_root_finding.test_normmax_grad",
    "ينتماكس_تيست_روت_فيندينج_تيست_نورماكس_جراد_مولتيبل_الفاس": "entmax.test_root_finding.test_normmax_grad_multiple_alphas",
    "ينتماكس_تيست_روت_فيندينج_تيست_ينتماكس_15": "entmax.test_root_finding.test_entmax15",
    "ينتماكس_تيست_روت_فيندينج_تيست_ينتماكس_جراد": "entmax.test_root_finding.test_entmax_grad",
    "ينتماكس_تيست_روت_فيندينج_تيست_ينتماكس_جراد_مولتيبل_الفاس": "entmax.test_root_finding.test_entmax_grad_multiple_alphas",
    "ينتماكس_تيست_روت_فيندينج_تيست_ينتماكس_كوريكت_مولتيبل_الفاس": "entmax.test_root_finding.test_entmax_correct_multiple_alphas",
    "ينتماكس_تيست_لوسيس_تيست_فهرس_يجنوريد": "entmax.test_losses.test_index_ignored",
    "ينتماكس_تيست_لوسيس_تيست_لوس": "entmax.test_losses.test_loss",
    "ينتماكس_تيست_لوسيس_تيست_نون_نيج": "entmax.test_losses.test_non_neg",
    "ينتماكس_تيست_ماسك_تيست_ماسك": "entmax.test_mask.test_mask",
    "ينتماكس_تيست_ماسك_تيست_ماسك_الفاس": "entmax.test_mask.test_mask_alphas",
    "ينتماكس_روت_فيندينج_بودجيت_تنصيف": "entmax.root_finding.BudgetBisect",
    "ينتماكس_روت_فيندينج_بودجيت_تنصيف_2": "entmax.root_finding.budget_bisect",
    "ينتماكس_روت_فيندينج_بودجيت_تنصيف_فوروارد": "entmax.root_finding.BudgetBisect.forward",
    "ينتماكس_روت_فيندينج_بودجيت_تنصيف_فونكتيون": "entmax.root_finding.BudgetBisectFunction",
    "ينتماكس_روت_فيندينج_بودجيت_تنصيف_فونكتيون_باكوارد": "entmax.root_finding.BudgetBisectFunction.backward",
    "ينتماكس_روت_فيندينج_بودجيت_تنصيف_فونكتيون_فوروارد": "entmax.root_finding.BudgetBisectFunction.forward",
    "ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف": "entmax.root_finding.SparsemaxBisect",
    "ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_2": "entmax.root_finding.sparsemax_bisect",
    "ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_فوروارد": "entmax.root_finding.SparsemaxBisect.forward",
    "ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_فونكتيون": "entmax.root_finding.SparsemaxBisectFunction",
    "ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_فونكتيون_باكوارد": "entmax.root_finding.SparsemaxBisectFunction.backward",
    "ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_فونكتيون_فوروارد": "entmax.root_finding.SparsemaxBisectFunction.forward",
    "ينتماكس_روت_فيندينج_نورماكس_تنصيف": "entmax.root_finding.NormmaxBisect",
    "ينتماكس_روت_فيندينج_نورماكس_تنصيف_2": "entmax.root_finding.normmax_bisect",
    "ينتماكس_روت_فيندينج_نورماكس_تنصيف_فوروارد": "entmax.root_finding.NormmaxBisect.forward",
    "ينتماكس_روت_فيندينج_نورماكس_تنصيف_فونكتيون": "entmax.root_finding.NormmaxBisectFunction",
    "ينتماكس_روت_فيندينج_نورماكس_تنصيف_فونكتيون_باكوارد": "entmax.root_finding.NormmaxBisectFunction.backward",
    "ينتماكس_روت_فيندينج_نورماكس_تنصيف_فونكتيون_فوروارد": "entmax.root_finding.NormmaxBisectFunction.forward",
    "ينتماكس_روت_فيندينج_ينتماكس_تنصيف": "entmax.root_finding.EntmaxBisect",
    "ينتماكس_روت_فيندينج_ينتماكس_تنصيف_2": "entmax.root_finding.entmax_bisect",
    "ينتماكس_روت_فيندينج_ينتماكس_تنصيف_فوروارد": "entmax.root_finding.EntmaxBisect.forward",
    "ينتماكس_روت_فيندينج_ينتماكس_تنصيف_فونكتيون": "entmax.root_finding.EntmaxBisectFunction",
    "ينتماكس_روت_فيندينج_ينتماكس_تنصيف_فونكتيون_باكوارد": "entmax.root_finding.EntmaxBisectFunction.backward",
    "ينتماكس_روت_فيندينج_ينتماكس_تنصيف_فونكتيون_فوروارد": "entmax.root_finding.EntmaxBisectFunction.forward",
    "ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس": "entmax.losses.SparsemaxBisectLoss",
    "ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_2": "entmax.losses.sparsemax_bisect_loss",
    "ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_فونكتيون": "entmax.losses.SparsemaxBisectLossFunction",
    "ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_فونكتيون_بروجيكت": "entmax.losses.SparsemaxBisectLossFunction.project",
    "ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_فونكتيون_فوروارد": "entmax.losses.SparsemaxBisectLossFunction.forward",
    "ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_فونكتيون_وميجا": "entmax.losses.SparsemaxBisectLossFunction.omega",
    "ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_لوس": "entmax.losses.SparsemaxBisectLoss.loss",
    "ينتماكس_لوسيس_سبارسيماكس_لوس": "entmax.losses.SparsemaxLoss",
    "ينتماكس_لوسيس_سبارسيماكس_لوس_2": "entmax.losses.sparsemax_loss",
    "ينتماكس_لوسيس_سبارسيماكس_لوس_فونكتيون": "entmax.losses.SparsemaxLossFunction",
    "ينتماكس_لوسيس_سبارسيماكس_لوس_فونكتيون_بروجيكت": "entmax.losses.SparsemaxLossFunction.project",
    "ينتماكس_لوسيس_سبارسيماكس_لوس_فونكتيون_فوروارد": "entmax.losses.SparsemaxLossFunction.forward",
    "ينتماكس_لوسيس_سبارسيماكس_لوس_فونكتيون_وميجا": "entmax.losses.SparsemaxLossFunction.omega",
    "ينتماكس_لوسيس_سبارسيماكس_لوس_لوس": "entmax.losses.SparsemaxLoss.loss",
    "ينتماكس_لوسيس_نورماكس_تنصيف_لوس": "entmax.losses.NormmaxBisectLoss",
    "ينتماكس_لوسيس_نورماكس_تنصيف_لوس_2": "entmax.losses.normmax_bisect_loss",
    "ينتماكس_لوسيس_نورماكس_تنصيف_لوس_فونكتيون": "entmax.losses.NormmaxBisectLossFunction",
    "ينتماكس_لوسيس_نورماكس_تنصيف_لوس_فونكتيون_بروجيكت": "entmax.losses.NormmaxBisectLossFunction.project",
    "ينتماكس_لوسيس_نورماكس_تنصيف_لوس_فونكتيون_فوروارد": "entmax.losses.NormmaxBisectLossFunction.forward",
    "ينتماكس_لوسيس_نورماكس_تنصيف_لوس_فونكتيون_وميجا": "entmax.losses.NormmaxBisectLossFunction.omega",
    "ينتماكس_لوسيس_نورماكس_تنصيف_لوس_لوس": "entmax.losses.NormmaxBisectLoss.loss",
    "ينتماكس_لوسيس_ينتماكس_15_لوس": "entmax.losses.Entmax15Loss",
    "ينتماكس_لوسيس_ينتماكس_15_لوس_2": "entmax.losses.entmax15_loss",
    "ينتماكس_لوسيس_ينتماكس_15_لوس_فونكتيون": "entmax.losses.Entmax15LossFunction",
    "ينتماكس_لوسيس_ينتماكس_15_لوس_فونكتيون_بروجيكت": "entmax.losses.Entmax15LossFunction.project",
    "ينتماكس_لوسيس_ينتماكس_15_لوس_فونكتيون_فوروارد": "entmax.losses.Entmax15LossFunction.forward",
    "ينتماكس_لوسيس_ينتماكس_15_لوس_فونكتيون_وميجا": "entmax.losses.Entmax15LossFunction.omega",
    "ينتماكس_لوسيس_ينتماكس_15_لوس_لوس": "entmax.losses.Entmax15Loss.loss",
    "ينتماكس_لوسيس_ينتماكس_تنصيف_لوس": "entmax.losses.EntmaxBisectLoss",
    "ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_2": "entmax.losses.entmax_bisect_loss",
    "ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_فونكتيون": "entmax.losses.EntmaxBisectLossFunction",
    "ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_فونكتيون_بروجيكت": "entmax.losses.EntmaxBisectLossFunction.project",
    "ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_فونكتيون_فوروارد": "entmax.losses.EntmaxBisectLossFunction.forward",
    "ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_فونكتيون_وميجا": "entmax.losses.EntmaxBisectLossFunction.omega",
    "ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_لوس": "entmax.losses.EntmaxBisectLoss.loss",
}

ENTMAX_CONSTS = {
}

IMPORT_MODULES = ['entmax', 'entmax.activations', 'entmax.losses', 'entmax.root_finding', 'entmax.test_losses', 'entmax.test_mask', 'entmax.test_root_finding', 'entmax.test_topk']
IMPORT_CHECK = r"(?<![\w.])(?:entmax)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ENTMAX_HELP = [
    "# entmax - مكتبة entmax للغة APL",
]

_ENTMAX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _entmax_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ENTMAX_CONSTS:
        return ENTMAX_CONSTS[word]
    if word in ENTMAX_FUNCS:
        return ENTMAX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ENTMAX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ENTMAX_TOKEN.sub(_entmax_replace, text)
