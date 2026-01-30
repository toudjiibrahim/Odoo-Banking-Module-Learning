from odoo import models, fields, api
from odoo.exceptions import ValidationError
from random import randint

class MyBankAccount(models.Model):
    _name="my_bank.account"
    _description="Bank Account Information"
    _rec_name="account_number"

    name=fields.Char(string="Account Holder Name", required=True)

    account_number=fields.Char(
        string="Account Number",  
        required=True,
        readonly=True,
        copy=False,
        default=lambda self: self._generate_account_number(),
    )

    balance=fields.Float(string="Balance", default=0.0, readonly=True)

    active=fields.Boolean(string="Active",default=True)

    account_type=fields.Selection([
            ("savings","Savings"),
            ("checking","Checking")
        ], string="Account Type", default="savings", required=True)

    date_opened=fields.Date(string="Date Opened", default=fields.Date.context_today, readonly=True)

    @api.constrains("balance","account_type")
    def _check_balance(self):
        for rec in self:
            if rec.account_type=="savings" and rec.balance<0:
                raise ValidationError("Savings accounts cannot have a negative balance!")

    @api.model
    def _generate_account_number(self):
        return "".join([ str(randint(0,9)) for _ in range(10)])
    
    def action_deposit(self):
        for rec in self:
            rec.balance += 100.0

    def action_withdraw(self):
        for rec in self:
            new_balance=rec.balance - 100.0

            if rec.account_type=="savings" and new_balance<0:
                raise ValidationError("Savings accounts cannot have a negative balance!")

            rec.balance=new_balance
    