#!/bin/sh
# Verify this entry: two runs must be byte-identical, and the entry must
# pass the bounty gate — UTF-8, exactly one sentence, 1-180 characters,
# not only whitespace.
set -e
cd "$(dirname "$0")"

python3 main.py /tmp/avh-verify-run1.txt
python3 main.py /tmp/avh-verify-run2.txt

cmp /tmp/avh-verify-run1.txt /tmp/avh-verify-run2.txt
echo "deterministic: two runs byte-identical"

python3 -c "
text = open('/tmp/avh-verify-run1.txt', encoding='utf-8').read()
print('entry:', repr(text))
print('characters:', len(text))
assert '\n' not in text, 'entry must be a single line'
assert text.count('.') == 1 and text.endswith('.'), 'entry must be exactly one sentence'
assert 1 <= len(text) <= 180, 'entry must be 1-180 characters'
assert text.strip(), 'entry must not be only whitespace'
print('gate OK: one sentence, 1-180 chars, not blank')
"

rm -f /tmp/avh-verify-run1.txt /tmp/avh-verify-run2.txt
