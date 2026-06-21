# -*- coding: utf-8 -*-
import json
import random
import os
from src.config import CATEGORIES

# 針對不同消費類別定義模擬的商店名稱與描述
TEMPLATES = {
    "domestic_general": [
        "全聯福利中心", "台灣中油", "台電電費", "台灣大哥大電信費", 
        "Uber搭車", "蝦皮購物-個人賣家", "屈臣氏", "大潤發"
    ],
    "overseas_general": [
        "Amazon JP", "App Store 訂閱", "Google Play 商店", "Netflix 月費", 
        "日本松本清藥妝", "日旅飯店住宿", "淘寶網購", "Klook 國外行程"
    ],
    "uniform_store_icash": [
        "7-ELEVEN-信義店", "星巴克-台北門市", "康是美-藥妝", 
        "速邁樂加油站-民生站", "統一時代百貨", "Mister Donut"
    ],
    "linepay_payment": [
        "Line Pay - 50嵐", "Line Pay - 瓦城餐廳", "Line Pay - 誠品書店", 
        "Line Pay - 博客來", "Line Pay - momo購物網", "Line Pay - 台灣高鐵"
    ]
}

def generate_transactions(count=100, seed=42):
    """
    隨機生成指定筆數的消費明細，並以固定隨機種子確保實驗的可重複性。
    """
    random.seed(seed)
    transactions = []
    
    # 類別權重，讓一般消費佔比稍高，特店佔比合理
    categories_pool = ["domestic_general", "overseas_general", "uniform_store_icash", "linepay_payment"]
    weights = [0.4, 0.2, 0.2, 0.2]
    
    for i in range(1, count + 1):
        category = random.choices(categories_pool, weights=weights)[0]
        desc_options = TEMPLATES[category]
        description = random.choice(desc_options)
        
        # 依類別設定合理的金額範圍
        if category == "domestic_general":
            amount = random.randint(100, 3000)
        elif category == "overseas_general":
            amount = random.randint(500, 15000)
        elif category == "uniform_store_icash":
            amount = random.randint(50, 1500)
        else: # linepay_payment
            amount = random.randint(100, 5000)
            
        transactions.append({
            "id": i,
            "category": category,
            "amount": amount,
            "description": description
        })
        
    return transactions

def save_transactions_to_json(transactions, filepath="data/mock_transactions.json"):
    """
    將生成的消費明細儲存至指定 JSON 檔案中。
    """
    # 確保資料夾存在
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(transactions, f, ensure_ascii=False, indent=4)
    print(f"成功生成並儲存 {len(transactions)} 筆模擬消費明細至 {filepath}")
