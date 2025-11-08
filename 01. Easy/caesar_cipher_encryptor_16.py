"""
Caesar Cipher Encryptor

Given a non-empty string of lowercase letters and a non-negative integer
representing a key, write a function that returns a new string obtained by
shifting every letter in the input string by k positions in the alphabet,
where k is the key.

Note that letters should "wrap" around the alphabet; in other words,
the letter 'z' shifted by one returns the letter 'a'.

Sample Input:
string = "xyz"
key = 2

Sample Output:
"zab"

Note:
- Input string contains only lowercase English letters
- Key can be any non-negative integer
"""

def caesar_cipher_encryptor(input: str, key: int):
    key = key % 26
    output = []
    for letter in input:
        ordinal_value = ord(letter) + key
        if ordinal_value <= 122:
            output.append(chr(ordinal_value))
        else:
            output.append(chr(96 + (ordinal_value % 122)))
    return ",".join(output)

print(caesar_cipher_encryptor(input="xyz", key=2))