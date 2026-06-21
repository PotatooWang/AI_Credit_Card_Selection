# -*- coding: utf-8 -*-
from src.config import UNIOPEN_RULES, LINEPAY_RULES

class CreditCard:
    def __init__(self, name):
        self.name = name
        self.total_spend = 0.0
        self.total_cashback = 0.0
        self.spend_by_category = {}
        self.cashback_by_category = {}
        
    def reset(self):
        self.total_spend = 0.0
        self.total_cashback = 0.0
        self.spend_by_category = {}
        self.cashback_by_category = {}

    def calculate_cashback(self, category, amount):
        """
        計算該筆消費在此卡刷卡可得的回饋金額。
        回傳: (總回饋金額, 加碼回饋金額)
        """
        raise NotImplementedError

    def charge(self, category, amount):
        """
        模擬刷卡扣款，更新卡片消費總額與回饋總額。
        """
        cashback, bonus = self.calculate_cashback(category, amount)
        self.total_spend += amount
        self.total_cashback += cashback
        
        self.spend_by_category[category] = self.spend_by_category.get(category, 0.0) + amount
        self.cashback_by_category[category] = self.cashback_by_category.get(category, 0.0) + cashback
        
        self._update_bonus(category, bonus)
        return cashback

    def _update_bonus(self, category, bonus):
        """
        子類別可在此更新加碼限額狀態。
        """
        pass


class UniopenCard(CreditCard):
    def __init__(self):
        super().__init__(UNIOPEN_RULES["name"])
        self.rules = UNIOPEN_RULES
        self.icash_pay_bonus_received = 0.0  # 累計已獲得的 8% 加碼點數
        
    def reset(self):
        super().reset()
        self.icash_pay_bonus_received = 0.0

    def calculate_cashback(self, category, amount):
        rates = self.rules["rates"]
        # 取得基本回饋率，若無該類別預設為 0
        base_rate = rates.get(category, 0.0)
        base_cashback = amount * base_rate
        
        bonus_cashback = 0.0
        # 判斷是否為統一集團且使用 icash Pay 支付
        if category == "uniform_store_icash":
            bonus_rate = self.rules["icash_pay_bonus"]["rate"]
            cap = self.rules["icash_pay_bonus"]["cap"]
            
            # 計算理論上加碼可拿回饋
            theoretical_bonus = amount * bonus_rate
            # 檢查是否已達上限
            remaining_cap = max(0.0, cap - self.icash_pay_bonus_received)
            bonus_cashback = min(theoretical_bonus, remaining_cap)
            
        total_cashback = base_cashback + bonus_cashback
        return total_cashback, bonus_cashback

    def _update_bonus(self, category, bonus):
        if category == "uniform_store_icash":
            self.icash_pay_bonus_received += bonus


class LinePayCard(CreditCard):
    def __init__(self):
        super().__init__(LINEPAY_RULES["name"])
        self.rules = LINEPAY_RULES
        self.line_pay_bonus_received = 0.0  # 累計已獲得的 4% 加碼點數
        
    def reset(self):
        super().reset()
        self.line_pay_bonus_received = 0.0

    def calculate_cashback(self, category, amount):
        rates = self.rules["rates"]
        base_rate = rates.get(category, 0.0)
        base_cashback = amount * base_rate
        
        bonus_cashback = 0.0
        # 判斷是否為使用 Line Pay 支付的特店通路
        if category == "linepay_payment":
            bonus_rate = self.rules["line_pay_bonus"]["rate"]
            cap = self.rules["line_pay_bonus"]["cap"]
            
            # 計算理論上加碼可拿回饋
            theoretical_bonus = amount * bonus_rate
            # 檢查是否已達上限
            remaining_cap = max(0.0, cap - self.line_pay_bonus_received)
            bonus_cashback = min(theoretical_bonus, remaining_cap)
            
        total_cashback = base_cashback + bonus_cashback
        return total_cashback, bonus_cashback

    def _update_bonus(self, category, bonus):
        if category == "linepay_payment":
            self.line_pay_bonus_received += bonus
