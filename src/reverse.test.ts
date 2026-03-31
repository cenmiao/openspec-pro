import { reverseString } from './reverse';

describe('reverseString', () => {
  it('should reverse a normal string', () => {
    expect(reverseString('hello')).toBe('olleh');
  });

  it('should handle empty string', () => {
    expect(reverseString('')).toBe('');
  });

  it('should handle string with special characters', () => {
    expect(reverseString('a@b#c')).toBe('c#b@a');
  });
});
