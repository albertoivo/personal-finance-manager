# transaction_factory.py

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory


class TransactionFactory:
    """
    Factory class for creating Transaction objects.
    
    This factory simplifies the creation of transactions by providing
    dedicated methods for each transaction type, eliminating the need
    to specify the category directly.
    """

    @staticmethod
    def create_income(amount):
        """
        Create an income transaction.
        
        Args:
            amount (float): The income amount.
            
        Returns:
            Transaction: A new income transaction.
        """
        return Transaction(amount, TransactionCategory.INCOME)

    @staticmethod
    def create_expense(amount):
        """
        Create an expense transaction.
        
        Args:
            amount (float): The expense amount.
            
        Returns:
            Transaction: A new expense transaction.
        """
        return Transaction(amount, TransactionCategory.EXPENSE)
