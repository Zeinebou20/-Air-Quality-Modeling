import pytest
import numpy as np
# استيراد الدوال مباشرة من ملف main الرئيسي بعد الدمج
from src.main import sommation_naive, sommation_kahan

def test_stabilite_numerique():
    """Vérifie la robustesse de l'algorithme de Kahan face à la non-associativité."""
    base_val = 1e16
    small_val = 1.0
    
    # مصفوفة تجريبية تحاكي الفجوة الرقمية المعالجة
    tableau = [base_val] + [small_val] * 10
    
    res_naive = sommation_naive(tableau)
    res_kahan = sommation_kahan(tableau)
    
    # التأكد من أن خوارزمية كاهان استطاعت الحفاظ على الدقة وتجاوزت الجمع البدائي
    assert res_kahan > res_naive
    assert res_kahan == (base_val + 10.0)