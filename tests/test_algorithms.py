# -*- coding: utf-8 -*-
import pytest
from src.models import UniopenCard, LinePayCard
from src.algorithms import greedy_allocation, random_allocation

def test_basic_cashback_calculation():
    """
    測試基礎回饋率計算是否正確。
    """
    uni_card = UniopenCard()
    lp_card = LinePayCard()
    
    # 國內一般消費
    cb_uni, _ = uni_card.calculate_cashback("domestic_general", 1000)
    cb_lp, _ = lp_card.calculate_cashback("domestic_general", 1000)
    assert cb_uni == 10.0   # 1000 * 1% = 10
    assert cb_lp == 10.0    # 1000 * 1% = 10

    # 國外一般消費
    cb_uni, _ = uni_card.calculate_cashback("overseas_general", 1000)
    cb_lp, _ = lp_card.calculate_cashback("overseas_general", 1000)
    assert cb_uni == 20.0   # 1000 * 2% = 20
    assert cb_lp == 28.0    # 1000 * 2.8% = 28


def test_uniopen_icash_pay_cap():
    """
    測試中信 Uniopen 卡在 icash Pay 行動支付時的加碼回饋上限 (300元)
    """
    uni_card = UniopenCard()
    
    # 11% 回饋：3% 基本 + 8% 加碼。
    # 消費 3750 元剛好達到 8% 的 300元上限 (3750 * 0.08 = 300)
    cb, bonus = uni_card.calculate_cashback("uniform_store_icash", 3750)
    assert bonus == 300.0
    assert cb == 3750 * 0.03 + 300.0  # 112.5 + 300 = 412.5
    
    # 執行扣款更新狀態
    uni_card.charge("uniform_store_icash", 3750)
    assert uni_card.icash_pay_bonus_received == 300.0
    
    # 再次消費，加碼額度應該為 0，只剩 3% 基本回饋
    cb2, bonus2 = uni_card.calculate_cashback("uniform_store_icash", 1000)
    assert bonus2 == 0.0
    assert cb2 == 30.0  # 1000 * 3% = 30
    
    # 測試扣款
    uni_card.charge("uniform_store_icash", 1000)
    assert uni_card.total_cashback == 412.5 + 30.0


def test_line_pay_bonus_cap():
    """
    測試 Line Pay 卡的加碼上限機制 (加碼 4% 上限 200元)
    """
    lp_card = LinePayCard()
    
    # 5% 回饋：1% 基本 + 4% 加碼。
    # 消費 5000 元加碼為 5000 * 0.04 = 200元 (達到上限)
    cb, bonus = lp_card.calculate_cashback("linepay_payment", 5000)
    assert bonus == 200.0
    assert cb == 5000 * 0.01 + 200.0  # 50 + 200 = 250
    
    lp_card.charge("linepay_payment", 5000)
    assert lp_card.line_pay_bonus_received == 200.0
    
    # 再次消費，僅剩 1% 回饋
    cb2, bonus2 = lp_card.calculate_cashback("linepay_payment", 1000)
    assert bonus2 == 0.0
    assert cb2 == 10.0  # 1000 * 1% = 10


def test_greedy_algorithm_choices():
    """
    測試貪婪演算法的選擇邏輯是否正確。
    """
    uni_card = UniopenCard()
    lp_card = LinePayCard()
    cards = [uni_card, lp_card]
    
    # 交易列表：
    # 1. 國外消費 1000 元 (應該選 Line Pay，因為 2.8% > 2%)
    # 2. 統一集團 icash 1000 元 (應該選 Uniopen，因為 11% > 1%)
    txs = [
        {"id": 1, "category": "overseas_general", "amount": 1000, "description": "國外刷卡"},
        {"id": 2, "category": "uniform_store_icash", "amount": 1000, "description": "星巴克"}
    ]
    
    records, total_cb = greedy_allocation(txs, cards)
    
    # 檢查第一筆選擇
    assert records[0]["chosen_card"] == lp_card.name
    assert records[0]["cashback"] == 28.0
    
    # 檢查第二筆選擇
    assert records[1]["chosen_card"] == uni_card.name
    assert records[1]["cashback"] == 110.0  # 1000 * 11% = 110
    
    assert total_cb == 138.0
