# test_transaction_factory.py

import unittest
from transaction.transaction_factory import TransactionFactory
from transaction.transaction_category import TransactionCategory


class TestTransactionFactory(unittest.TestCase):
    """Test cases for TransactionFactory."""

    def test_create_income_returns_income_transaction(self):
        """Test that create_income returns a transaction with INCOME category."""
        transaction = TransactionFactory.create_income(100)
        self.assertEqual(transaction.category, TransactionCategory.INCOME)

    def test_create_income_has_correct_amount(self):
        """Test that create_income sets the correct amount."""
        transaction = TransactionFactory.create_income(250.50)
        self.assertEqual(transaction.amount, 250.50)

    def test_create_expense_returns_expense_transaction(self):
        """Test that create_expense returns a transaction with EXPENSE category."""
        transaction = TransactionFactory.create_expense(50)
        self.assertEqual(transaction.category, TransactionCategory.EXPENSE)

    def test_create_expense_has_correct_amount(self):
        """Test that create_expense sets the correct amount."""
        transaction = TransactionFactory.create_expense(75.25)
        self.assertEqual(transaction.amount, 75.25)


if __name__ == "__main__":
    unittest.main()
