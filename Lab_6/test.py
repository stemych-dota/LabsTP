import unittest
from unittest.mock import patch
from bank_acc import BankAccount


class TestBankAccount(unittest.TestCase):
    def test_create(self):
        acc = BankAccount("123", 100)
        self.assertEqual(acc.getBalance(), 100)

        acc = BankAccount("123")
        self.assertEqual(acc.getBalance(), 0)

    def test_invalid_balance(self):
        with self.assertRaises(ValueError):
            BankAccount("123", -100)

    def test_deposit(self):
        acc = BankAccount("123", 100)
        acc.deposit(50)
        self.assertEqual(acc.getBalance(), 150)

    def test_invalid_deposit(self):
        acc = BankAccount("123", 100)

        with self.assertRaises(ValueError):
            acc.deposit(0)

        with self.assertRaises(ValueError):
            acc.deposit(-50)

    def test_withdraw(self):
        acc = BankAccount("123", 100)
        acc.withdraw(50)
        self.assertEqual(acc.getBalance(), 50)

        acc.withdraw(50)
        self.assertEqual(acc.getBalance(), 0)

    def test_insufficient_funds(self):
        acc = BankAccount("123", 100)

        with self.assertRaisesRegex(ValueError, "Insufficient funds"):
            acc.withdraw(150)

    def test_invalid_withdraw(self):
        acc = BankAccount("123", 100)

        with self.assertRaises(ValueError):
            acc.withdraw(0)

        with self.assertRaises(ValueError):
            acc.withdraw(-50)

    def test_balance(self):
        acc = BankAccount("123", 100)
        acc.deposit(200)
        acc.withdraw(50)
        self.assertEqual(acc.getBalance(), 250)

    def test_mock(self):
        acc = BankAccount("123", 100)

        with patch.object(acc, "getBalance", return_value=50) as mock:
            with self.assertRaisesRegex(ValueError, "Insufficient funds"):
                acc.withdraw(60)

            mock.assert_called_once()

        self.assertEqual(acc.getBalance(), 100)


if __name__ == "__main__":
    unittest.main()