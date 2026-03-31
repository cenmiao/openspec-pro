"""
Test suite for reverse_string module.
TDD Red Phase: These tests should fail initially because reverse_string is not implemented.
"""

from reverse import reverse_string

def test_reverse_normal_string():
    """Test reversing a normal string"""
    assert reverse_string('hello') == 'olleh'

def test_reverse_empty_string():
    """Test reversing an empty string"""
    assert reverse_string('') == ''

def test_reverse_special_characters():
    """Test reversing a string with special characters"""
    assert reverse_string('a@b#c') == 'c#b@a'

if __name__ == '__main__':
    # Run tests
    test_reverse_normal_string()
    test_reverse_empty_string()
    test_reverse_special_characters()
    print("All tests passed!")
