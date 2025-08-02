'''
Regular Expression in Python:

Python RegEx, also known as regular expressions, is a special sequence of characters forming a pattern to find a string or set of strings.

Basic Functions:

search() - it returns the matched object.
match() - It checks if the starting of a string matches the pattern.
findall() - It finds all the matches in a string and returns their list. 
sub() - It replaces the matches of the pattern with the specified string.


Special Characters:
\ (Backslash) escapes metacharacters or signals a particular sequence.
^ (Caret) is used to match the beginning of a string.
. (Dot) matches all characters except a newline.
[] (Square Brackets) matches one of the characters within brackets.
$ (Dollar Sign) matches the end of the string. 

Special Sequences:
\s to match a whitespace character.
\w to match an alphanumeric character.
\W to match a non-alphanumeric character.  
\d to match a digit. 
\D to match a non-digit character.
\S to match a non-whitespace character.

Quantifiers:

? to match 0 or 1 repetition of the preceding pattern.
{n,} to match n or more repetitions of the preceding pattern.
{n} to match n repetitions of the preceding pattern.
{n,m} to match between n and m repetitions of the preceding pattern.

* to match 0 or more occurences of the preceding pattern.
+ to match 1 or more occurences of the preceding pattern.
'''

'''
import re
pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
compiled_pattern = re.compile(pattern)
text = """
Here are some email addresses:
john.doe@example.com
jane_doe123@my-email.org
support@website.net
vaishu123@gmail.com
vijaya235@yahoo.co.in
"""
matches = compiled_pattern.findall(text)
print(matches)
'''

import re

xml_content = """
<authors>
  <author>
    <name>Saravanan C</name>
  </author>
  <author>
    <name>Dr. A. Kumar</name>
  </author>
    <author>
    <name>Dr. Rohit</name>
  </author>
</authors>
"""

author_names = re.findall(r'<name>(.*?)</name>', xml_content)

print("Author Names Found:")
for name in author_names:
    print(name)


























