# test_orbitalpha.py
"""
Tests for OrbitAlpha module.
"""

import unittest
from orbitalpha import OrbitAlpha

class TestOrbitAlpha(unittest.TestCase):
    """Test cases for OrbitAlpha class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = OrbitAlpha()
        self.assertIsInstance(instance, OrbitAlpha)
        
    def test_run_method(self):
        """Test the run method."""
        instance = OrbitAlpha()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
