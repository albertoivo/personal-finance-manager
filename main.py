"""This module serves as the entry point for the program."""
from balance.balance import Balance
from balance.balance_observer import LowBalanceAlertObserver
from balance.balance_observer import PrintObserver
from transaction.transaction_factory import TransactionFactory
from transaction.transaction_adapter import TransactionAdapter
from transaction.external_income_transaction import ExternalFreelanceIncome


def main():
    print("Adding transactions...")
   
    # Create balance and add observers
    balance = Balance.get_instance()
    balance.reset()
    
    # Add observers
    print_observer = PrintObserver()
    low_balance_observer = LowBalanceAlertObserver(threshold=100)
    
    balance.register_observer(print_observer)
    balance.register_observer(low_balance_observer)

    # Create standard transactions using Factory Method pattern
    transactions = [
        TransactionFactory.create_income(100),
        TransactionFactory.create_expense(50),
        TransactionFactory.create_income(200),
        TransactionFactory.create_expense(75),
    ]

    # Create an external income transaction (via Adapter pattern)
    freelance_income = ExternalFreelanceIncome(1200, "INV-98765", "Mobile App Project")
    adapter = TransactionAdapter(freelance_income)
    adapted_transaction = adapter.to_transaction()

    all_transactions = transactions + [adapted_transaction]

    # Apply all transactions to balance
    for transaction in all_transactions:
        balance.apply_transaction(transaction)
    
    # Print final balance summary
    print(balance.summary())

if __name__ == "__main__":
    main()
