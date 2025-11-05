from user.person import Person
import pandas as pd 
from bank_operation.bank_opration import BankOperation
from employee.employee import Employee

class Admin(Person):
    def __init__(self, firstname, lastname, password):
        super().__init__(firstname, lastname)
        self.password = password
        self.bank_opration = BankOperation()
        self.employee = Employee(firstname, lastname, self.password)
        self.df = pd.read_csv(r'C:\Users\user1131\anaconda3\bank_p\employee\employees_sample.csv')
        self.df_c = pd.read_csv(r'C:\Users\user1131\anaconda3\bank_p\bank_operation\bank_customers.csv')

    def log_in(self, username, password):
        df = pd.read_csv(r'C:\Users\user1131\anaconda3\bank_p\employee\bank_admins.csv')
        log = df[(df['username'] == username) & (df['password'] == password)]
        if log.empty:
            print(f'{username} not found')
            return None
        else:
            print(f'welcome{username}')
            return log
        
    

    def viwe_employee(self):
         print(self.df[['firstname, lastname, username, password, emp_id']])



    def add_emplpyee(self, firstname, lastname, username, password, emp_id):
        if self.df[((self.df['username'] == username) & (self.df['emp_id'] == emp_id))]:
            print('this employee exists')
        else:
            new_emp = {
                'firstname': firstname,
                'lastname': lastname,
                'username': username,
                'password': password,
                'emp_id': emp_id
            }
            self.df = pd.concat([self.df, pd.DataFrame([new_emp])], ignore_index=True)
            self.bank_opration.save_empdata_base()
    


    def delete_employee(self, username, emp_id):
        self.df = self.df[~((self.df['username'] == username) & (self.df['emp_id'] == emp_id))]
        self.bank_opration.save_empdata_base()
        

    def viwe_customer(self):
        self.employee.viwe_customers()
        


    def delete_customer(self, lastname, accuont_id):
        self.employee.delete_customer(lastname, accuont_id)

    def add_customer(self, first_name, last_name, username, password, account_type, account_id, deposit):
        self.employee.add_customer(first_name, last_name, username, password, account_type, account_id, deposit)

    def log_out(self, username, password):
      df = pd.read_csv(r'C:\Users\user1131\anaconda3\bank_p\employee\bank_admins.csv')
      log_out = df[((df['username'] == username) & (df['password'] == password))]
      if log_out.empty:
          print(f'{username}is wrong')
          return None
      else:
          print(f'see you later {username}')
          return log_out
       


