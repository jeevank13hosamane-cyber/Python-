class BankAccount:
    def __init__(self, account_holder, account_number):
        # Initialize the public attribute 'account_holder' with the provided parameter
        self.account_holder=account_holder
        #  Initialize the protected attribute '_transaction_count' to 0
        self._transaction_count=0
        #  Initialize the private attribute '__balance' to 0
        # NOTE: Private attributes use double underscore prefix
        self.__balance=0
        #  Initialize the private attribute '__account_number' with the provided parameter
        self.__account_number=account_number
    # Public methods
    def deposit(self, amount):
        #  Check if amount is greater than 0
        #  If valid, add amount to the private __balance attribute
        #  Call the protected _update_transaction_count() method
        # Return the new balance
        # If amount is not valid, return None
        if amount > 0:
            self.__balance+=amount
            self._update_transaction_count()
            return self.__balance
        else:
            return None
    
    def get_balance(self):
        #  Return the current value of the private __balance attribute
        return self.__balance
    
    # Protected method
    def _update_transaction_count(self):
        # Increment the protected _transaction_count attribute by 1
        self._transaction_count+=1
