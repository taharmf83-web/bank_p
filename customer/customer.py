from user.person import Person
from bank_operation.bank_opration import BankOperation
class Customer(Person):
    def __init__(self, firstname, lastname):
        super().__init__(firstname, lastname)
        
        self.bank_operation = BankOperation()

    def _set_password(self, password):
        return self.bank_operation.get_password(password)
    
    def _set_username(self, username):
        return self.bank_operation.get_username(username)
        
    def _set_deposite(self, amount):
        return self.bank_operation.get_deposit(amount)

    def _set_account_type(self, acc_type):
        return self.bank_operation.set_accuont_type(acc_type)

    def sign_in(self):
        print(self.username, self.password)
        return self.bank_operation.sign_in(self.username, self.password)

    def sign_up(self,username, pasdword, amount, acc_type):
        self.username = self._set_username(username)
        self.password = self._set_password(pasdword)
        self.deposite = self._set_deposite(amount)
        self.acc_type = self._set_account_type(acc_type)
        self.bank_operation.sign_up([self.firstname, self.lastname, self.username, self.password, self.deposite, self.acc_type ])
        


    def viwe_amount(self):
        return self.bank_operation.show_amount(self.username, self.password)
            

    def tracsaction_deposit(self, account_id, amount):
        self.bank_operation.deposit_tr(account_id,amount)

    def transaction_withraw(self, account_id, amount):
        self.bank_operation.withdraw_tr(account_id, amount)       

    def delete_account(self):
        self.bank_operation.delete_account(self.username, self.password)


    def transaction_card_by_card(self, sender_card, receiver_card, amount):
        self.bank_operation.transaction_cr(sender_card, receiver_card, amount)
        
        

    def log_in(self):
        bool = self.bank_operation.chek_acc()
        if bool:
            self.sign_in()
        else:
            self.sign_up()
            self.sign_in()


