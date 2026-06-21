# -*- coding: utf-8 -*-
import time
from src.algorithms import random_allocation, greedy_allocation
from src.models import UniopenCard, LinePayCard
from tabulate import tabulate

def run_experiment(transactions):
    """
    執行完整的實驗，比較「隨機分配法」與「貪婪演算法」的結果與效能。
    """
    # 創建卡片實例
    uni_card = UniopenCard()
    lp_card = LinePayCard()
    cards = [uni_card, lp_card]
    
    # 1. 執行隨機分配法並測量時間
    start_time = time.perf_counter()
    random_records, random_total_cb = random_allocation(transactions, cards)
    random_duration = (time.perf_counter() - start_time) * 1_000_000 # 轉換為微秒
    
    # 記錄隨機分配完畢後的卡片狀態
    random_uni_spend = uni_card.total_spend
    random_uni_cb = uni_card.total_cashback
    random_uni_bonus_cap = (uni_card.icash_pay_bonus_received / uni_card.rules["icash_pay_bonus"]["cap"]) * 100
    
    random_lp_spend = lp_card.total_spend
    random_lp_cb = lp_card.total_cashback
    random_lp_bonus_cap = (lp_card.line_pay_bonus_received / lp_card.rules["line_pay_bonus"]["cap"]) * 100
    
    # 2. 執行貪婪演算法並測量時間
    start_time = time.perf_counter()
    greedy_records, greedy_total_cb = greedy_allocation(transactions, cards)
    greedy_duration = (time.perf_counter() - start_time) * 1_000_000 # 轉換為微秒
    
    # 記錄貪婪分配完畢後的卡片狀態
    greedy_uni_spend = uni_card.total_spend
    greedy_uni_cb = uni_card.total_cashback
    greedy_uni_bonus_cap = (uni_card.icash_pay_bonus_received / uni_card.rules["icash_pay_bonus"]["cap"]) * 100
    
    greedy_lp_spend = lp_card.total_spend
    greedy_lp_cb = lp_card.total_cashback
    greedy_lp_bonus_cap = (lp_card.line_pay_bonus_received / lp_card.rules["line_pay_bonus"]["cap"]) * 100
    
    # 3. 彙整指標
    total_spend = sum(tx["amount"] for tx in transactions)
    cb_improvement = greedy_total_cb - random_total_cb
    cb_improvement_percent = (cb_improvement / random_total_cb) * 100 if random_total_cb > 0 else 0.0
    
    # 4. 輸出終端機美化報表
    print("\n" + "="*60)
    print(" 實驗結果報告：信用卡回饋最佳化模擬 ".center(56, "="))
    print("="*60)
    
    summary_data = [
        ["總消費筆數", f"{len(transactions)} 筆", f"{len(transactions)} 筆", "相同"],
        ["總消費金額", f"${total_spend:,.2f}", f"${total_spend:,.2f}", "相同"],
        ["總回饋金額 (元)", f"${random_total_cb:,.2f}", f"${greedy_total_cb:,.2f}", f"+${cb_improvement:,.2f} ({cb_improvement_percent:+.2f}%)"],
        ["演算法執行時間", f"{random_duration:.2f} 微秒", f"{greedy_duration:.2f} 微秒", f"{(greedy_duration - random_duration):+.2f} 微秒"]
    ]
    
    print("\n[ 綜合效能與收益比較 ]")
    print(tabulate(summary_data, headers=["指標", "隨機分配法", "貪婪演算法", "差異比較"], tablefmt="grid"))
    
    card_usage_data = [
        ["中信 Uniopen 聯名卡", f"${random_uni_spend:,.2f}", f"${random_uni_cb:,.2f}", f"{random_uni_bonus_cap:.1f}%",
                              f"${greedy_uni_spend:,.2f}", f"${greedy_uni_cb:,.2f}", f"{greedy_uni_bonus_cap:.1f}%"],
        ["中信 Line Pay 卡", f"${random_lp_spend:,.2f}", f"${random_lp_cb:,.2f}", f"{random_lp_bonus_cap:.1f}%",
                              f"${greedy_lp_spend:,.2f}", f"${greedy_lp_cb:,.2f}", f"{greedy_lp_bonus_cap:.1f}%"]
    ]
    
    print("\n[ 信用卡個別使用明細 ]")
    print(tabulate(card_usage_data, headers=[
        "卡片名稱", "隨機-總刷卡額", "隨機-總回饋", "隨機-加碼限額使用率",
        "貪婪-總刷卡額", "貪婪-總回饋", "貪婪-加碼限額使用率"
    ], tablefmt="grid"))
    
    print("="*60)
    
    return {
        "random_total_cb": random_total_cb,
        "greedy_total_cb": greedy_total_cb,
        "cb_improvement": cb_improvement,
        "cb_improvement_percent": cb_improvement_percent,
        "random_duration_us": random_duration,
        "greedy_duration_us": greedy_duration,
        "random_records": random_records,
        "greedy_records": greedy_records
    }
