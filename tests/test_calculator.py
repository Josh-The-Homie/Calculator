# tests/test_calculator.py

import unittest
from src.calculator import Calculator


class TestCalculatorBasics(unittest.TestCase):
    
    def setUp(self):
        """Runs before each test - creates a fresh Calculator instance."""
        self.calc = Calculator()
    
    def test_add_normal(self):
        """Test normal addition."""
        result = self.calc.add(3, 5)
        self.assertEqual(result, 8)
    
    def test_add_negative(self):
        """Test addition with negative numbers."""
        result = self.calc.add(-3, 5)
        self.assertEqual(result, 2)
    
    def test_subtract_normal(self):
        """Test normal subtraction."""
        result = self.calc.subtract(10, 4)
        self.assertEqual(result, 6)
    
    def test_multiply_normal(self):
        """Test normal multiplication."""
        result = self.calc.multiply(3, 4)
        self.assertEqual(result, 12)
    
    def test_multiply_by_zero(self):
        """Test multiplication by zero."""
        result = self.calc.multiply(5, 0)
        self.assertEqual(result, 0)
    
    def test_divide_normal(self):
        """Test normal division."""
        result = self.calc.divide(10, 2)
        self.assertAlmostEqual(result, 5.0)
    
    def test_divide_with_float_result(self):
        """Test division that results in a float."""
        result = self.calc.divide(7, 2)
        self.assertAlmostEqual(result, 3.5)
    
    def test_divide_by_zero_raises(self):
        """Test that dividing by zero raises ZeroDivisionError."""
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(10, 0)