# -*- coding: utf-8 -*-
import random

def random_allocation(transactions, cards, seed=123):
    """
    隨機分配法：逐筆交易隨機選擇一張信用卡進行消費。
    """
    # 複製卡片實例以重置狀態，確保不影響其他演算法
    for card in cards:
        card.reset()
        
    random.seed(seed)
    records = []
    total_cashback = 0.0
    
    for tx in transactions:
        card = random.choice(cards)
        cashback = card.charge(tx["category"], tx["amount"])
        total_cashback += cashback
        
        records.append({
            "tx_id": tx["id"],
            "description": tx["description"],
            "category": tx["category"],
            "amount": tx["amount"],
            "chosen_card": card.name,
            "cashback": cashback
        })
        
    return records, total_cashback


def greedy_allocation(transactions, cards):
    """
    貪婪演算法：逐筆交易預估回饋金額，優先選擇回饋金最高者；若回饋金相同，則優先選擇額度加碼空間較大的卡片。
    """
    for card in cards:
        card.reset()
        
    records = []
    total_cashback = 0.0
    
    for tx in transactions:
        category = tx["category"]
        amount = tx["amount"]
        
        # 預估每張卡片的回饋
        estimations = []
        for card in cards:
            cb_val, bonus_val = card.calculate_cashback(category, amount)
            
            # 計算該卡剩餘的加碼額度以利平手時決策
            if card.name == "中信 Uniopen 聯名卡":
                rem_cap = max(0.0, card.rules["icash_pay_bonus"]["cap"] - card.icash_pay_bonus_received)
            elif card.name == "中信 Line Pay 卡":
                rem_cap = max(0.0, card.rules["line_pay_bonus"]["cap"] - card.line_pay_bonus_received)
            else:
                rem_cap = 0.0
                
            estimations.append({
                "card": card,
                "cashback": cb_val,
                "bonus": bonus_val,
                "remaining_cap": rem_cap
            })
            
        # 決定刷哪張卡
        # 優先條件 1: 預估回饋金額 (由高到低)
        # 優先條件 2: 卡片剩餘加碼空間 (由高到低，避免回饋回歸一般後卡死)
        estimations.sort(key=lambda x: (x["cashback"], x["remaining_cap"]), reverse=True)
        
        best_choice = estimations[0]["card"]
        cashback = best_choice.charge(category, amount)
        total_cashback += cashback
        
        records.append({
            "tx_id": tx["id"],
            "description": tx["description"],
            "category": tx["category"],
            "amount": tx["amount"],
            "chosen_card": best_choice.name,
            "cashback": cashback
        })
        
    return records, total_cashback
