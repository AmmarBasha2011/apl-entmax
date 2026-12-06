# مكتبة entmax للغة APL

مكتبة entmax للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `entmax`.

## التثبيت

```
عمار مكتبة تحميل entmax
```

أو من داخل مشروعك:

```apl
استورد entmax
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `entmax`، فلازم تكون متسطبة:

```
pip install entmax
```

## الكلمات اللي بتضيفها

**93 عنصراً عربياً** (الدوال: 93، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ينتماكس_اكتيفاتيونس_سبارسيماكس` | `entmax.activations.Sparsemax` | دالة |
| `ينتماكس_اكتيفاتيونس_سبارسيماكس_2` | `entmax.activations.sparsemax` | دالة |
| `ينتماكس_اكتيفاتيونس_سبارسيماكس_فوروارد` | `entmax.activations.Sparsemax.forward` | دالة |
| `ينتماكس_اكتيفاتيونس_سبارسيماكس_فونكتيون` | `entmax.activations.SparsemaxFunction` | دالة |
| `ينتماكس_اكتيفاتيونس_سبارسيماكس_فونكتيون_باكوارد` | `entmax.activations.SparsemaxFunction.backward` | دالة |
| `ينتماكس_اكتيفاتيونس_سبارسيماكس_فونكتيون_فوروارد` | `entmax.activations.SparsemaxFunction.forward` | دالة |
| `ينتماكس_اكتيفاتيونس_ينتماكس_15` | `entmax.activations.Entmax15` | دالة |
| `ينتماكس_اكتيفاتيونس_ينتماكس_15_2` | `entmax.activations.entmax15` | دالة |
| `ينتماكس_اكتيفاتيونس_ينتماكس_15_فوروارد` | `entmax.activations.Entmax15.forward` | دالة |
| `ينتماكس_اكتيفاتيونس_ينتماكس_15_فونكتيون` | `entmax.activations.Entmax15Function` | دالة |
| `ينتماكس_اكتيفاتيونس_ينتماكس_15_فونكتيون_باكوارد` | `entmax.activations.Entmax15Function.backward` | دالة |
| `ينتماكس_اكتيفاتيونس_ينتماكس_15_فونكتيون_فوروارد` | `entmax.activations.Entmax15Function.forward` | دالة |
| `ينتماكس_تيست_توبك_تيست_سبارسيماكس_توبك` | `entmax.test_topk.test_sparsemax_topk` | دالة |
| `ينتماكس_تيست_توبك_تيست_مابينج` | `entmax.test_topk.test_mapping` | دالة |
| `ينتماكس_تيست_توبك_تيست_ينتماكس_توبك` | `entmax.test_topk.test_entmax_topk` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_اربيتراري_ديمينسيون` | `entmax.test_root_finding.test_arbitrary_dimension` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_اربيتراري_ديمينسيون_جراد` | `entmax.test_root_finding.test_arbitrary_dimension_grad` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_بودجيت` | `entmax.test_root_finding.test_budget` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_بودجيت_جراد` | `entmax.test_root_finding.test_budget_grad` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_بودجيت_جراد_مولتيبل_ك` | `entmax.test_root_finding.test_budget_grad_multiple_k` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_سبارسيماكس` | `entmax.test_root_finding.test_sparsemax` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_سبارسيماكس_جراد` | `entmax.test_root_finding.test_sparsemax_grad` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_نورماكس` | `entmax.test_root_finding.test_normmax` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_نورماكس_جراد` | `entmax.test_root_finding.test_normmax_grad` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_نورماكس_جراد_مولتيبل_الفاس` | `entmax.test_root_finding.test_normmax_grad_multiple_alphas` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_ينتماكس_15` | `entmax.test_root_finding.test_entmax15` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_ينتماكس_جراد` | `entmax.test_root_finding.test_entmax_grad` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_ينتماكس_جراد_مولتيبل_الفاس` | `entmax.test_root_finding.test_entmax_grad_multiple_alphas` | دالة |
| `ينتماكس_تيست_روت_فيندينج_تيست_ينتماكس_كوريكت_مولتيبل_الفاس` | `entmax.test_root_finding.test_entmax_correct_multiple_alphas` | دالة |
| `ينتماكس_تيست_لوسيس_تيست_فهرس_يجنوريد` | `entmax.test_losses.test_index_ignored` | دالة |
| `ينتماكس_تيست_لوسيس_تيست_لوس` | `entmax.test_losses.test_loss` | دالة |
| `ينتماكس_تيست_لوسيس_تيست_نون_نيج` | `entmax.test_losses.test_non_neg` | دالة |
| `ينتماكس_تيست_ماسك_تيست_ماسك` | `entmax.test_mask.test_mask` | دالة |
| `ينتماكس_تيست_ماسك_تيست_ماسك_الفاس` | `entmax.test_mask.test_mask_alphas` | دالة |
| `ينتماكس_روت_فيندينج_بودجيت_تنصيف` | `entmax.root_finding.BudgetBisect` | دالة |
| `ينتماكس_روت_فيندينج_بودجيت_تنصيف_2` | `entmax.root_finding.budget_bisect` | دالة |
| `ينتماكس_روت_فيندينج_بودجيت_تنصيف_فوروارد` | `entmax.root_finding.BudgetBisect.forward` | دالة |
| `ينتماكس_روت_فيندينج_بودجيت_تنصيف_فونكتيون` | `entmax.root_finding.BudgetBisectFunction` | دالة |
| `ينتماكس_روت_فيندينج_بودجيت_تنصيف_فونكتيون_باكوارد` | `entmax.root_finding.BudgetBisectFunction.backward` | دالة |
| `ينتماكس_روت_فيندينج_بودجيت_تنصيف_فونكتيون_فوروارد` | `entmax.root_finding.BudgetBisectFunction.forward` | دالة |
| `ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف` | `entmax.root_finding.SparsemaxBisect` | دالة |
| `ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_2` | `entmax.root_finding.sparsemax_bisect` | دالة |
| `ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_فوروارد` | `entmax.root_finding.SparsemaxBisect.forward` | دالة |
| `ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_فونكتيون` | `entmax.root_finding.SparsemaxBisectFunction` | دالة |
| `ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_فونكتيون_باكوارد` | `entmax.root_finding.SparsemaxBisectFunction.backward` | دالة |
| `ينتماكس_روت_فيندينج_سبارسيماكس_تنصيف_فونكتيون_فوروارد` | `entmax.root_finding.SparsemaxBisectFunction.forward` | دالة |
| `ينتماكس_روت_فيندينج_نورماكس_تنصيف` | `entmax.root_finding.NormmaxBisect` | دالة |
| `ينتماكس_روت_فيندينج_نورماكس_تنصيف_2` | `entmax.root_finding.normmax_bisect` | دالة |
| `ينتماكس_روت_فيندينج_نورماكس_تنصيف_فوروارد` | `entmax.root_finding.NormmaxBisect.forward` | دالة |
| `ينتماكس_روت_فيندينج_نورماكس_تنصيف_فونكتيون` | `entmax.root_finding.NormmaxBisectFunction` | دالة |
| `ينتماكس_روت_فيندينج_نورماكس_تنصيف_فونكتيون_باكوارد` | `entmax.root_finding.NormmaxBisectFunction.backward` | دالة |
| `ينتماكس_روت_فيندينج_نورماكس_تنصيف_فونكتيون_فوروارد` | `entmax.root_finding.NormmaxBisectFunction.forward` | دالة |
| `ينتماكس_روت_فيندينج_ينتماكس_تنصيف` | `entmax.root_finding.EntmaxBisect` | دالة |
| `ينتماكس_روت_فيندينج_ينتماكس_تنصيف_2` | `entmax.root_finding.entmax_bisect` | دالة |
| `ينتماكس_روت_فيندينج_ينتماكس_تنصيف_فوروارد` | `entmax.root_finding.EntmaxBisect.forward` | دالة |
| `ينتماكس_روت_فيندينج_ينتماكس_تنصيف_فونكتيون` | `entmax.root_finding.EntmaxBisectFunction` | دالة |
| `ينتماكس_روت_فيندينج_ينتماكس_تنصيف_فونكتيون_باكوارد` | `entmax.root_finding.EntmaxBisectFunction.backward` | دالة |
| `ينتماكس_روت_فيندينج_ينتماكس_تنصيف_فونكتيون_فوروارد` | `entmax.root_finding.EntmaxBisectFunction.forward` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس` | `entmax.losses.SparsemaxBisectLoss` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_2` | `entmax.losses.sparsemax_bisect_loss` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_فونكتيون` | `entmax.losses.SparsemaxBisectLossFunction` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_فونكتيون_بروجيكت` | `entmax.losses.SparsemaxBisectLossFunction.project` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_فونكتيون_فوروارد` | `entmax.losses.SparsemaxBisectLossFunction.forward` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_فونكتيون_وميجا` | `entmax.losses.SparsemaxBisectLossFunction.omega` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_تنصيف_لوس_لوس` | `entmax.losses.SparsemaxBisectLoss.loss` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_لوس` | `entmax.losses.SparsemaxLoss` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_لوس_2` | `entmax.losses.sparsemax_loss` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_لوس_فونكتيون` | `entmax.losses.SparsemaxLossFunction` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_لوس_فونكتيون_بروجيكت` | `entmax.losses.SparsemaxLossFunction.project` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_لوس_فونكتيون_فوروارد` | `entmax.losses.SparsemaxLossFunction.forward` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_لوس_فونكتيون_وميجا` | `entmax.losses.SparsemaxLossFunction.omega` | دالة |
| `ينتماكس_لوسيس_سبارسيماكس_لوس_لوس` | `entmax.losses.SparsemaxLoss.loss` | دالة |
| `ينتماكس_لوسيس_نورماكس_تنصيف_لوس` | `entmax.losses.NormmaxBisectLoss` | دالة |
| `ينتماكس_لوسيس_نورماكس_تنصيف_لوس_2` | `entmax.losses.normmax_bisect_loss` | دالة |
| `ينتماكس_لوسيس_نورماكس_تنصيف_لوس_فونكتيون` | `entmax.losses.NormmaxBisectLossFunction` | دالة |
| `ينتماكس_لوسيس_نورماكس_تنصيف_لوس_فونكتيون_بروجيكت` | `entmax.losses.NormmaxBisectLossFunction.project` | دالة |
| `ينتماكس_لوسيس_نورماكس_تنصيف_لوس_فونكتيون_فوروارد` | `entmax.losses.NormmaxBisectLossFunction.forward` | دالة |
| `ينتماكس_لوسيس_نورماكس_تنصيف_لوس_فونكتيون_وميجا` | `entmax.losses.NormmaxBisectLossFunction.omega` | دالة |
| `ينتماكس_لوسيس_نورماكس_تنصيف_لوس_لوس` | `entmax.losses.NormmaxBisectLoss.loss` | دالة |
| `ينتماكس_لوسيس_ينتماكس_15_لوس` | `entmax.losses.Entmax15Loss` | دالة |
| `ينتماكس_لوسيس_ينتماكس_15_لوس_2` | `entmax.losses.entmax15_loss` | دالة |
| `ينتماكس_لوسيس_ينتماكس_15_لوس_فونكتيون` | `entmax.losses.Entmax15LossFunction` | دالة |
| `ينتماكس_لوسيس_ينتماكس_15_لوس_فونكتيون_بروجيكت` | `entmax.losses.Entmax15LossFunction.project` | دالة |
| `ينتماكس_لوسيس_ينتماكس_15_لوس_فونكتيون_فوروارد` | `entmax.losses.Entmax15LossFunction.forward` | دالة |
| `ينتماكس_لوسيس_ينتماكس_15_لوس_فونكتيون_وميجا` | `entmax.losses.Entmax15LossFunction.omega` | دالة |
| `ينتماكس_لوسيس_ينتماكس_15_لوس_لوس` | `entmax.losses.Entmax15Loss.loss` | دالة |
| `ينتماكس_لوسيس_ينتماكس_تنصيف_لوس` | `entmax.losses.EntmaxBisectLoss` | دالة |
| `ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_2` | `entmax.losses.entmax_bisect_loss` | دالة |
| `ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_فونكتيون` | `entmax.losses.EntmaxBisectLossFunction` | دالة |
| `ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_فونكتيون_بروجيكت` | `entmax.losses.EntmaxBisectLossFunction.project` | دالة |
| `ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_فونكتيون_فوروارد` | `entmax.losses.EntmaxBisectLossFunction.forward` | دالة |
| `ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_فونكتيون_وميجا` | `entmax.losses.EntmaxBisectLossFunction.omega` | دالة |
| `ينتماكس_لوسيس_ينتماكس_تنصيف_لوس_لوس` | `entmax.losses.EntmaxBisectLoss.loss` | دالة |
