# -*- coding: utf-8 -*-

# 消費類別定義
CATEGORIES = {
    "DOMESTIC_GENERAL": "domestic_general",       # 國內一般消費
    "OVERSEAS_GENERAL": "overseas_general",       # 國外一般消費
    "UNIFORM_STORE_ICASH": "uniform_store_icash", # 統一集團指定通路 (使用 icash Pay)
    "LINEPAY_PAYMENT": "linepay_payment"           # 一般通路 (使用 Line Pay 支付)
}

# 中信 Uniopen 聯名卡規則
UNIOPEN_RULES = {
    "name": "中信 Uniopen 聯名卡",
    "rates": {
        "domestic_general": 0.01,       # 1% 回饋無上限
        "overseas_general": 0.02,       # 2% 回饋無上限
        "uniform_store_icash": 0.03,    # 3% 基本回饋無上限
        "linepay_payment": 0.01          # 視為國內一般消費 1% 回饋無上限
    },
    "icash_pay_bonus": {
        "rate": 0.08,                   # 綁定 icash Pay 於統一集團通路額外加碼 8% (合計 11%)
        "cap": 300.0                    # 每月加碼上限 300 元
    }
}

# 中信 Line Pay 卡規則
LINEPAY_RULES = {
    "name": "中信 Line Pay 卡",
    "rates": {
        "domestic_general": 0.01,       # 1% 回饋無上限
        "overseas_general": 0.028,      # 2.8% 回饋無上限
        "uniform_store_icash": 0.01,    # 視為國內一般消費 1% 回饋無上限 (非 Line Pay 支付)
        "linepay_payment": 0.01          # 1% 基本回饋無上限
    },
    "line_pay_bonus": {
        "rate": 0.04,                   # 使用 Line Pay 額外加碼 4% (合計 5%)
        "cap": 200.0                    # 每月加碼回饋上限 200 元 (只計算 4% 加碼部分)
    }
}
