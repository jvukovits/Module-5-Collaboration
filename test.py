from fractions import Fraction
import unittest

from my_sum import sum

class TestSum(unittest.TestCase):
    def test_list_int(self):
        
        # Test that it can sum the list of integers.
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)

    def test_list_fraction(self):
        
        #Test that it can sum the list of fractions.
        data = [Fraction(1, 4), Fraction(1, 4), Fraction(2, 5)]
        result = sum(data)
        self.assertEqual(result, 1)

if __name__=="__main__":
    unittest.main()
    
# Test results for the first test show the sum of the integers equals (==) 6.
# Test results for the second test show that the sum of the fractions does not equal (!=) 1.
# Asserton error is raised because the results did not equal the argument in question.
