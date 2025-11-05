import pandas as pd

class BankOperation:
    def __init__(self):
        self.data_base_path = r'C:\Users\user1131\anaconda3\bank_p\bank_customers.csv'
        self.df =pd.DataFrame(pd.read_csv(self.data_base_path))
        self.data_employee_path = r'C:\Users\user1131\anaconda3\bank_p\employee\employees_sample.csv'
        self.df_e = pd.read_csv(self.data_employee_path)

    def convert_type(self):
       self.df['username'] = self.df['username'].astype('string')
       self.save_data_base()

              

    def delete_account(self, username, password):
        self.df = self.df[~((self.df["username"] == username) & (self.df["password"] == password))]
        self.save_data_base()

    def save_data_base(self):
        self.df.to_csv(self.data_base_path, index=False)

    def save_empdata_base(self):
        self.df_e.to_csv(self.data_employee_path, index=False)    

    def sign_in(self, username, password):
        return self.df[(self.df['username'] == username) & (self.df['password'] == password)]
    
    def is_exist(self, username, password):
     return not self.df[
        (self.df["username"] == username) & 
        (self.df["password"] == password)].empty

    def append_to_dataframe(self, data):
        
        if not isinstance(data):
            print("Invalid data format. Data must be a dictionary.")
            return
        new_row = pd.DataFrame([data])
        self.df = pd.concat([self.df, new_row], ignore_index=True)
        self.save_data_base()
        print("New record added successfully.")
    

    def sign_up(self,data):
        if not self.is_exist(data["username"], data["password"]):
            self.append_to_dataframe(data)
            self.save_data_base()


    def get_username(self, username):
        if type(username) == str and len(username) == 10:
            return username
        else:
            raise Exception("please attention to rules")
        
    def get_password(self, password):
          if type(password) == str:
            return password
          else:
            raise Exception(f"{password} is {type(password)} but should be str")
          
    def get_deposit(self, amount):
         if type(amount) == int and amount > 50:
            return amount
         else:
            raise Exception("please attention to rules")
         

    def set_accuont_type(self, acc_type):
          if acc_type == 'SAV' or acc_type == 'CRD' or acc_type == 'CHK':
            return acc_type
          else:
            raise Exception("please attention to rules")
                 
            
    def chek_acc(self, account_id):
        if account_id in self.df['account_id'].values:
            return True
        else:
            return False    
        
    def show_amount(self, username, password,):
        return self.df[(self.df['username'] == username) & (self.df['password'] == password)]['amount'].values[0]


    def deposit_tr(self, account_id, amount):
        if amount <= 0:
            print('this account dose not existe.')
            return
        if account_id not in self.df['account_id'].values:
            print('This account does not exist')
            return
        self.df.loc[self.df['account_id'] == account_id, 'deposit'] += amount
        self.save_data_base()

    

    def withdraw_tr(self, account_id, amount):
        if account_id not in self.df['account_id'].values:
            print('this account dose not existe')
            return

        balance = self.df.loc[self.df['account_id'] == account_id, 'deposit'].values[0]
        if amount >= balance:
            print('There is not enough money.')
            return
        self.df.loc[self.df['account_id'] == account_id, 'deposit'] -= amount
        self.save_data_base()


    def transaction_validation(self, sender_card, receiver_card, amount):
         if sender_card not in self.df['card_number'].values:
             print('Sender account does not exist.')
             return False

    
         if receiver_card not in self.df['card_number'].values:
             print('Receiver account does not exist.')
             return False

 
         if amount <= 0:
             print('Invalid amount.')
             return False

   
         balance = self.df.loc[self.df['card_number'] == sender_card, 'deposit'].values[0]
         if amount > balance:
             print('There is not enough money.')
             return False
         return True



    def transaction_cr(self, sender_card, receiver_card, amount):
        if not self.transaction_validation(sender_card, receiver_card, amount):
             return
    
        self.df.loc[self.df['card_number'] == sender_card, 'deposit'] -= amount
        self.df.loc[self.df['card_number'] == receiver_card, 'deposit'] += amount
        
        self.save_data_base()
        print(f'Transaction successful! {amount} transferred from {sender_card} to {receiver_card}')



    