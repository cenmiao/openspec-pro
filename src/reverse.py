"""
String reversal module.
TDD Green Phase: Minimal implementation to pass tests.
"""

def reverse_string(s: str) -> str:
    """
    Reverse a string.

    Args:
        s: Input string to reverse

    Returns:
        Reversed string

    Examples:
        >>> reverse_string('hello')
        'olleh'
        >>> reverse_string('')
        ''
        >>> reverse_string('a@b#c')
        'c#b@a'
    """
    return s[::-1]
