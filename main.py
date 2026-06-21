# -*- coding: utf-8 -*-
import os
import json
from src.generator import generate_transactions, save_transactions_to_json
from src.simulator import run_experiment

def main():
    print("正在初始化信用卡消費最佳化演算法專案實驗...")
    
    # 定義檔案路徑
    data_dir = "data"
    transactions_file = os.path.join(data_dir, "mock_transactions.json")
    results_file = os.path.join(data_dir, "experiment_results.json")
    
    # 1. 產生模擬消費紀錄 (100筆，使用固定的 seed=42 以求實驗一致性)
    if not os.path.exists(transactions_file):
        print("未偵測到現有消費資料，正在自動生成模擬消費紀錄...")
        txs = generate_transactions(count=100, seed=42)
        save_transactions_to_json(txs, transactions_file)
    else:
        print(f"偵測到現有消費紀錄：{transactions_file}，讀取中...")
        with open(transactions_file, "r", encoding="utf-8") as f:
            txs = json.load(f)
            
    # 2. 執行模擬實驗與指標對比
    results = run_experiment(txs)
    
    # 3. 儲存實驗結果摘要以便後續分析 (排除明細，只存統計)
    summary_results = {
        "metrics": {
            "total_transactions": len(txs),
            "total_spend": sum(t["amount"] for t in txs),
            "random_total_cashback": results["random_total_cb"],
            "greedy_total_cashback": results["greedy_total_cb"],
            "improvement": results["cb_improvement"],
            "improvement_percentage": results["cb_improvement_percent"],
            "random_execution_time_us": results["random_duration_us"],
            "greedy_execution_time_us": results["greedy_duration_us"]
        }
    }
    
    with open(results_file, "w", encoding="utf-8") as f:
        json.dump(summary_results, f, ensure_ascii=False, indent=4)
    print(f"\n實驗摘要數據已成功寫入至：{results_file}")
    print("您可以前往該檔案查看結構化數據，或閱讀專案 README 獲取詳細教學！")

if __name__ == "__main__":
    main()
