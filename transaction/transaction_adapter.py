# transaction_adapter.py

from transaction.transaction import Transaction
from transaction.transaction_category import TransactionCategory

class TransactionAdapter:
    def __init__(self, external_transaction):
        self.external_transaction = external_transaction

    def to_transaction(self):
        """Convert an external transaction to a standard Transaction."""
        amount = self.external_transaction.amount
        
        # Determine category based on the external transaction type
        if hasattr(self.external_transaction, 'typ'):
            if self.external_transaction.typ == "income":
                category = TransactionCategory.INCOME
            else:
                category = TransactionCategory.EXPENSE
        else:
            # Default to EXPENSE if no type is specified
            category = TransactionCategory.EXPENSE
        
        return Transaction(amount, category)
