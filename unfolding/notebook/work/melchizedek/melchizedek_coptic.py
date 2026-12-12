# Melchizedek (NHC IX,1): the Coptic fit of the long fills (stage 6, §13).
# Proposed Sahidic wording for each long fill, laid against the seat line by line.
# A broken line that is construed gives the whole proposed line with the supplied letters in ⟦ ⟧;
# the letters outside ⟦ ⟧ must be the seat's surviving letters, in order.
# A broken line that is not construed is "absorbed": its open space counts toward the block, its letters are not used.
import re

SEAT = '/home/claude/repos/alexanarch/data/corpora/nag-hammadi/text/coptic/nhc-ix-melchizedek.txt'
W = 18.56          # mean letters per complete seat line (226 lines with balanced brackets; sd 1.82)
SD = 1.82

def nlet(s):
    s = re.sub(r'<\d?|\d?>|\d', '', s)
    return sum(1 for ch in s if 'Ⲁ' <= ch <= '⳿' or 'Ϣ' <= ch <= 'ϯ' or ch == '.')

def seat_lines():
    L = open(SEAT, encoding='utf-8').read().split('\n')
    return {i + 1: l for i, l in enumerate(L) if i >= 4}

def surviving(line):
    """Letters standing outside the editors' brackets, and the open space the brackets mark."""
    out = re.sub(r'\[[^\]]*\]?', '', line)
    out = re.sub(r'&`[^$]*\$', '', out)
    return ''.join(ch for ch in out if 'Ⲁ' <= ch <= '⳿' or 'Ϣ' <= ch <= 'ϯ')

def proposed_surviving(p):
    return ''.join(ch for ch in re.sub(r'⟦[^⟧]*⟧', '', p) if 'Ⲁ' <= ch <= '⳿' or 'Ϣ' <= ch <= 'ϯ')

def supplied(p):
    return sum(nlet(x) for x in re.findall(r'⟦([^⟧]*)⟧', p))

# key: lost lines (the editors' count), construed lines {seat line: proposed}, absorbed lines, the Coptic of the lost lines
FIT = [
dict(key='L1', lost=16,
 construed={
  66: '⟦ⲉⲃⲟⲗ ϩⲛ̄ ⲛⲉⲧ⟧ⲙⲟⲟⲩ⟦ⲧ ⲁⲩⲱ⟧',
  67: '⟦ⲡⲉϥⲣⲁⲛ ⲡⲉ ⲡ⟧ⲗⲟ⟦ⲅⲟⲥ ⲙ̄ⲡⲛⲟⲩ⟧-',
  69: 'ⲛ̄ⲣⲙ̄⟦ⲛ̄ϩⲏⲧ ⲙⲛ̄ ⲛ̄ⲥⲟⲫⲟⲥ ⲁⲩⲱ⟧',
  70: 'ⲙⲛ̄⟦ⲛ̄ⲥⲁ ⲧⲣⲉϥⲧⲱⲱⲛ ϩⲛ̄ ⲛⲉⲧ⟧-',
  71: 'ⲙⲟⲟ⟦ⲩⲧ⟧ⲛ̄⟦ϥⲥⲱⲟⲩϩ ⲉϩⲟⲩⲛ ⲙ̄ⲙⲁ⟧',
 }, absorbed=[],
 block='ⲧⲉ ⲁⲩⲱ ϥⲛⲁⲕⲱ ⲛ̄ⲧⲉϥⲟⲩⲛⲁⲙ ⲉϫⲱⲓ̈ ⲛ̄ϥϫⲟⲟⲥ ϫⲉ ⲙ̄ⲡⲣ̄ⲣ̄ϩⲟⲧⲉ ⲁⲛⲟⲕ ⲡⲉ ⲡϣⲟⲣⲡ̄ ⲁⲩⲱ ⲧϩⲁⲉ ⲁⲩⲱ ⲡⲉⲧⲟⲛϩ̄ ⲁⲩⲱ ⲁⲓⲙⲟⲩ ⲁⲩⲱ ⲉⲓⲥ ϩⲏⲏⲧⲉ ϯⲟⲛϩ̄ ϣⲁ ⲉⲛⲉϩ ⲛ̄ⲉⲛⲉϩ ⲁⲩⲱ ⲟⲩⲛ̄ⲧⲁⲓ̈ ⲙ̄ⲙⲁⲩ ⲛ̄ⲛ̄ϣⲟϣⲧ̄ ⲙ̄ⲡⲙⲟⲩ ⲙⲛ̄ ⲁⲙⲛ̄ⲧⲉ ⲥϩⲁⲓ̈ ϭⲉ ⲛ̄ⲛⲉⲛⲧⲁⲕⲛⲁⲩ ⲉⲣⲟⲟⲩ ⲙⲛ̄ ⲛⲉⲧϣⲟⲟⲡ ⲙⲛ̄ ⲛⲉⲧⲛⲁϣⲱⲡⲉ ⲙⲛ̄ⲛ̄ⲥⲁ ⲛⲁⲓ̈ ⲁⲩⲱ ϥⲛⲁⲟⲩⲱⲛϩ̄ ⲉⲃⲟⲗ ϩⲛ̄ ⲧⲙⲏⲧⲉ ⲛ̄ⲛ̄ⲗⲩⲭⲛⲓⲁ ⲉⲧⲉ ⲛⲁⲓ̈ ⲛⲉ ⲛ̄ⲉⲕⲕⲗⲏⲥⲓⲁ ⲁⲩⲱ ϥⲛⲁϭⲱⲗⲡ̄ ⲉⲃⲟⲗ ⲙ̄ⲡⲙⲩⲥⲧⲏⲣⲓⲟⲛ ⲙ̄ⲡⲥⲁϣϥ̄ ⲛ̄ⲥⲓⲟⲩ ⲙⲛ̄ ⲧⲥⲁϣϥⲉ ⲛ̄ⲗⲩⲭⲛⲓⲁ ⲛ̄'),
dict(key='L2', lost=16,
 construed={
  78: 'ϩⲁⲡⲉ⟦ⲥ⟧ⲏⲧ ⲙ̄ⲡⲕⲁϩ ⟦ⲉⲩϫⲱ ⲙ̄⟧-',
  79: '⟦ⲙⲟⲥ ϫⲉ ⲡⲉ⟧ⲟⲟⲩ ⲙ⟦ⲛ̄ ⲡⲁⲙⲁϩⲧⲉ ϣⲁ⟧',
  80: '⟦ⲉⲛⲉϩ ⲁⲩ⟧ⲟⲩ⟦ⲱϣⲧ̄ ⲛⲁϥ⟧',
  81: '⟦ⲁⲩⲱ ⲁⲓ⟧ ⲛⲁⲩ ⟦ⲉⲡϩⲓⲉⲓⲃ⟧',
  82: '⟦ⲡⲁⲓ̈ ⲉⲧ⟧ⲙⲉ ⟦ⲙ̄ⲙⲟⲟⲩ ⲁⲩⲱ ⲁϥ⟧-',
 }, absorbed=[],
 block='ⲃⲟⲗⲟⲩ ⲉⲃⲟⲗ ϩⲛ̄ ⲛⲉⲩⲛⲟⲃⲉ ϩⲙ̄ ⲡⲉϥⲥⲛⲟϥ ⲁⲩⲱ ⲁⲓⲥⲱⲧⲙ̄ ⲉⲧⲥⲙⲏ ⲛ̄ϩⲁϩ ⲛ̄ⲁⲅⲅⲉⲗⲟⲥ ⲉⲩϫⲱ ⲙ̄ⲙⲟⲥ ϫⲉ ϥⲙ̄ⲡϣⲁ ⲛ̄ϭⲓ ⲡϩⲓⲉⲓⲃ ⲉⲛⲧⲁⲩϣⲁⲁⲧϥ̄ ⲉϫⲓ ⲛ̄ⲧϭⲟⲙ ⲙⲛ̄ ⲡⲉⲟⲟⲩ ⲙⲛ̄ ⲡⲥⲙⲟⲩ ⲁⲩⲱ ⲥⲉϫⲱ ⲛ̄ⲟⲩϩⲱⲥ ⲛ̄ⲃⲣ̄ⲣⲉ ⲉⲩϫⲱ ⲙ̄ⲙⲟⲥ ϫⲉ ⲕⲙ̄ⲡϣⲁ ⲉϫⲓ ⲙ̄ⲡϫⲱⲱⲙⲉ ⲁⲩⲱ ⲉⲟⲩⲱⲛ ⲛ̄ⲛⲉϥⲥⲫⲣⲁⲅⲓⲥ ϫⲉ ⲁⲩϣⲁⲁⲧⲕ̄ ⲁⲩⲱ ⲁⲕϣⲟⲡ ⲙ̄ⲡⲛⲟⲩⲧⲉ ϩⲙ̄ ⲡⲉⲕⲥⲛⲟϥ ⲉⲃⲟⲗ ϩⲛ̄ ⲫⲩⲗⲏ ⲛⲓⲙ ⲙⲛ̄ ⲁⲥⲡⲉ ⲛⲓⲙ ⲙⲛ̄ ⲗⲁⲟⲥ ⲛⲓⲙ ⲙⲛ̄ ϩⲉⲑⲛⲟⲥ ⲛⲓⲙ ⲁⲩⲱ ⲁⲕⲁⲁⲩ ⲙ̄ⲡⲉⲛⲛⲟⲩⲧⲉ ⲛ̄ⲟⲩⲙⲛ̄ⲧⲉⲣⲟ ⲙⲛ̄ ϩⲉⲛⲟⲩⲏⲏⲃ ⲛⲁⲓ̈ ⲛⲉ'),
dict(key='L3', lost=14,
 construed={
  145: '⟦ⲉⲡⲓ⟧ⲱⲧ ⲙ̄ⲡⲧⲏ⟦ⲣ⟧ϥ̄ ⟦ⲉⲓⲙⲏⲧⲓ⟧',
  152: '⟦ⲛⲉⲧϩⲙ̄ ⲡⲕ⟧ⲟⲥⲙ⟦ⲟⲥ ⲙⲛ̄ ⲛⲉⲧ⟧',
  153: '⟦ϩⲙ̄ ⲡⲛⲟ⟧ⲙⲟⲥ ⟦ⲛ̄ⲧⲟⲟⲩ ⲛⲉ⟧',
  154: '⟦ⲉⲧⲛⲏⲩ⟧ ⲉϫⲓ ⲃ⟦ⲁⲡⲧⲓⲥⲙⲁ⟧',
 }, absorbed=[(146, 'ϩⲓⲧⲛ̄ⲧⲡⲓⲥⲧⲓⲥ'), (147, None), (148, None), (149, None), (150, None)],
 block='ⲛ̄ⲧⲁⲩⲧⲃ̄ⲃⲟⲟⲩ ⲅⲁⲣ ϩⲓⲧⲛ̄ ⲧⲡⲣⲟⲥⲫⲟⲣⲁ ⲙ̄ⲡⲉϥⲥⲱⲙⲁ ⲛ̄ⲟⲩⲥⲟⲡ ⲙⲁⲣⲟⲩⲡⲣⲟⲥⲉⲣⲭⲉ ϭⲉ ϩⲛ̄ ⲟⲩϩⲏⲧ ⲙ̄ⲙⲉ ϩⲛ̄ ⲟⲩⲡⲗⲏⲣⲟⲫⲟⲣⲓⲁ ⲛ̄ⲡⲓⲥⲧⲓⲥ ⲉⲁⲩϫⲱⲕⲙ̄ ⲙ̄ⲡⲥⲱⲙⲁ ϩⲛ̄ ⲟⲩⲙⲟⲟⲩ ⲉϥⲧⲟⲩⲃⲏⲩ ⲙⲁⲣⲟⲩⲁⲙⲁϩⲧⲉ ⲛ̄ⲧϩⲟⲙⲟⲗⲟⲅⲓⲁ ⲛ̄ⲧⲉϩⲉⲗⲡⲓⲥ ⲛⲁⲓ̈ ⲛⲉ ⲛⲉⲛⲧⲁⲩⲉⲓⲱ ⲛ̄ⲛⲉⲩⲥⲧⲟⲗⲏ ⲁⲩⲟⲩⲟⲃϣⲟⲩ ϩⲙ̄ ⲡⲉⲥⲛⲟϥ ⲙ̄ⲡϩⲓⲉⲓⲃ ⲉⲧⲃⲉ ⲡⲁⲓ̈ ⲥⲉⲁϩⲉⲣⲁⲧⲟⲩ ⲙ̄ⲡⲉⲙⲧⲟ ⲉⲃⲟⲗ ⲙ̄ⲡⲑⲣⲟⲛⲟⲥ ⲙ̄ⲡⲛⲟⲩⲧⲉ ⲁⲩⲱ ⲡϩⲓⲉⲓⲃ ⲡⲉⲧⲛⲁϫⲓⲙⲟⲉⲓⲧ ϩⲏⲧⲟⲩ ⲉϩⲉⲛⲡⲏⲅⲏ ⲙ̄ⲙⲟⲟⲩ ⲙ̄ⲡⲱⲛϩ̄ ⲁⲩⲱ ⲡⲉⲧⲟⲃⲉ ⲙⲁⲣⲉϥⲉⲓ ⲡⲉⲧⲟⲩⲱϣ ⲙⲁⲣⲉϥϫⲓ ⲙ̄ⲡⲙⲟⲟⲩ ⲙ̄ⲡⲱⲛϩ̄ ϩⲛ̄ ⲟⲩⲇⲱⲣⲉⲁ'),
dict(key='L4', lost=14,
 construed={
  164: '⟦ⲛⲉⲧϫⲓ ⲃⲁⲡⲧⲓⲥ⟧ⲙⲁ ⲉⲩ⟦ϥⲓ⟧',
  165: '⟦ⲙ̄ⲡⲉϥⲣⲁⲛ ϩⲓ⟧ϫⲛ̄ ⟦ⲛⲉⲩϩⲏ⟧',
  167: '⟦ⲉⲧⲉⲧⲛ̄ϣⲁⲛ⟧ⲁⲓⲧ⟦ⲉⲓ ⲙ̄ⲙⲟϥ⟧',
  168: '⟦ϥⲥⲱⲧⲙ̄ ⲉⲣⲱⲧⲛ̄⟧ ϩⲓⲧⲟ⟦ⲟⲧϥ̄ ⲙ̄⟧',
  169: '⟦ⲡϣⲏⲣⲉ ⲙ̄ⲙⲉ⟧ ⲛ̄ⲧⲉ ⲡ⟦ⲉⲓⲱⲧ⟧',
 }, absorbed=[],
 block='ⲥⲉⲛⲁⲟⲩϫⲁⲓ̈ ⲁⲩⲱ ⲛⲉϥϩⲙ̄ϩⲁⲗ ⲛⲁϣⲙ̄ϣⲉ ⲙ̄ⲙⲟϥ ⲁⲩⲱ ⲥⲉⲛⲁⲛⲁⲩ ⲉⲡⲉϥϩⲟ ⲁⲩⲱ ⲛ̄ⲛⲉ ⲟⲩϣⲏ ϣⲱⲡⲉ ϫⲉ ϫⲉ ⲡϫⲟⲉⲓⲥ ⲡⲛⲟⲩⲧⲉ ⲡⲉⲧⲛⲁⲣ̄ⲟⲩⲟⲉⲓⲛ ⲉⲣⲟⲟⲩ ⲁⲩⲱ ⲥⲉⲛⲁⲣ̄ⲣ̄ⲣⲟ ϣⲁ ⲉⲛⲉϩ ⲧⲉⲛⲟⲩ ⲅⲁⲣ ⲡⲃⲁⲡⲧⲓⲥⲙⲁ ⲡⲉⲧⲧⲟⲩϫⲟ ⲙ̄ⲙⲟⲟⲩ ϩⲓⲧⲛ̄ ⲧⲁⲛⲁⲥⲧⲁⲥⲓⲥ ⲛ̄ⲓ̄ⲥ̄ ⲡⲉⲭ̄ⲥ̄ ⲡⲉⲧϣⲟⲟⲡ ϩⲓ ⲟⲩⲛⲁⲙ ⲙ̄ⲡⲛⲟⲩⲧⲉ ⲉⲁⲩϩⲩⲡⲟⲧⲁⲥⲥⲉ ⲛⲁϥ ⲛ̄ϭⲓ ⲛ̄ⲁⲅⲅⲉⲗⲟⲥ ⲙⲛ̄ ⲛ̄ⲉⲝⲟⲩⲥⲓⲁ ⲙⲛ̄ ⲛ̄ϭⲟⲙ ⲁⲩⲱ ⲧⲁⲓ̈ ⲧⲉ ⲧⲡⲁⲣⲣⲏⲥⲓⲁ ⲉⲧⲉ ⲟⲩⲛ̄ⲧⲏⲧⲛ̄ ⲙ̄ⲙⲁⲩ ϩⲁⲧⲉϥϩⲏ ϫⲉ'),
dict(key='L5', lost=16,
 construed={
  231: '⟦ⲙ̄ⲡⲣ̄ⲥϩⲁⲓ̈ⲥⲟⲩ⟧ ϯⲛⲁⲕⲁⲣⲱⲉⲓ ⲇⲉ',
  232: '⟦ⲉⲧⲃⲉ ⲛ̄ⲕⲟⲟⲩ⟧ⲉ: ⲁⲛⲟⲛ ⲅⲁⲣ ⲛ⟦ⲉ⟧',
 }, absorbed=[],
 block='ⲙ̄ⲡⲱⲛϩ̄ ⲛⲁⲓ̈ ⲉⲛⲧⲁⲩⲥϩⲁⲓ̈ ⲛ̄ⲛⲉⲩⲣⲁⲛ ϩⲙ̄ ⲡϫⲱⲱⲙⲉ ⲙ̄ⲡⲱⲛϩ̄ ϫⲓⲛ ⲧⲕⲁⲧⲁⲃⲟⲗⲏ ⲙ̄ⲡⲕⲟⲥⲙⲟⲥ ⲛⲁⲓ̈ ⲉⲧϩⲁⲣⲉϩ ⲉⲛⲉⲛⲧⲟⲗⲏ ⲙ̄ⲡⲛⲟⲩⲧⲉ ⲁⲩⲱ ⲉⲩⲁⲙⲁϩⲧⲉ ⲛ̄ⲧⲙⲛ̄ⲧⲙⲛ̄ⲧⲣⲉ ⲛ̄ⲓ̄ⲥ̄ ⲁⲩⲱ ⲛ̄ⲥⲉⲛⲁϥⲱⲧⲉ ⲁⲛ ⲉⲃⲟⲗ ⲛ̄ⲛⲉⲩⲣⲁⲛ ⲁⲗⲗⲁ ⲥⲉⲛⲁⲟⲩⲟⲛϩⲟⲩ ⲉⲃⲟⲗ ⲙ̄ⲡⲉⲙⲧⲟ ⲉⲃⲟⲗ ⲙ̄ⲡⲉⲓⲱⲧ ⲁⲩⲱ ⲥⲉⲛⲁⲙⲟⲟϣⲉ ⲛⲙ̄ⲙⲁϥ ϩⲛ̄ ϩⲉⲛϩⲟⲉⲓⲧⲉ ⲉⲩⲟⲩⲟⲃϣ̄ ⲁⲩⲱ ⲁⲓⲥⲱⲧⲙ̄ ⲉⲩⲥⲙⲏ ⲉⲃⲟⲗ ϩⲛ̄ ⲧⲡⲉ ⲉⲥϫⲱ ⲙ̄ⲙⲟⲥ ϫⲉ ⲁⲣⲓⲥⲫⲣⲁⲅⲓⲍⲉ ⲛ̄ⲛⲉⲛⲧⲁⲩϣⲁϫⲉ ⲙ̄ⲙⲟⲟⲩ ⲛ̄ϭⲓ ⲡⲥⲁϣϥ̄ ⲛ̄ϩⲣⲟⲩⲃⲃⲁⲓ̈ ⲁⲩⲱ'),
dict(key='L6', lost=15,
 construed={}, absorbed=[(241, 'ⲙⲡⲛⲟⲩⲧⲉ'), (242, None), (243, None), (244, None), (245, None)],
 block='ⲉⲧϫⲟⲥⲉ ⲙⲛ̄ ⲛⲉⲧⲛⲙ̄ⲙⲁⲕ ⲛⲉⲧⲉ ⲙ̄ⲡⲟⲩϫⲱϩⲙ̄ ⲙⲛ̄ ϩⲓⲟⲙⲉ ⲉⲩⲟ ⲛ̄ⲁⲧⲧⲱⲗⲙ̄ ⲁⲩⲱ ⲙ̄ⲡⲟⲩϩⲉ ⲉⲩϭⲟⲗ ϩⲛ̄ ⲧⲟⲩⲧⲁⲡⲣⲟ ⲛⲁⲓ̈ ⲛⲉ ⲉⲧⲟⲩⲏϩ ⲛ̄ⲥⲁ ⲡϩⲓⲉⲓⲃ ⲉⲙⲁ ⲛⲓⲙ ⲉⲧϥⲛⲁⲃⲱⲕ ⲉⲣⲟⲟⲩ ⲛⲁⲓ̈ ⲛⲉⲛⲧⲁⲩϣⲟⲡⲟⲩ ⲉⲃⲟⲗ ϩⲛ̄ ⲛ̄ⲣⲱⲙⲉ ⲛ̄ⲁⲡⲁⲣⲭⲏ ⲙ̄ⲡⲛⲟⲩⲧⲉ ⲙⲛ̄ ⲡϩⲓⲉⲓⲃ ⲁⲩⲱ ϥⲛⲁϯ ⲛ̄ⲧⲉϥϭⲟⲙ ⲙ̄ⲡⲉϥⲙⲛ̄ⲧⲣⲉ ⲥⲛⲁⲩ ⲁⲩⲱ ⲥⲉⲛⲁⲡⲣⲟⲫⲏⲧⲉⲩⲉ ⲛ̄ϣⲟ ⲙⲛ̄ ϣⲏⲧ ⲙⲛ̄ ⲥⲉ ⲛ̄ϩⲟⲟⲩ ⲉⲩϭⲟⲟⲗⲉ ⲛ̄ϩⲉⲛⲥⲁⲕⲕⲟⲥ ⲛⲁⲓ̈ ⲛⲉ ⲡⲃⲱ ⲛ̄ϫⲟⲉⲓⲧ ⲥⲛⲁⲩ ⲙⲛ̄ ⲧⲗⲩⲭⲛⲓⲁ ⲥⲛⲧⲉ ⲉⲧⲁϩⲉⲣⲁⲧⲟⲩ ⲙ̄ⲡⲉⲙⲧⲟ ⲉⲃⲟⲗ ⲙ̄ⲡϫⲟⲉⲓⲥ ⲙ̄ⲡⲕⲁϩ ⲁⲩⲱ ⲡⲉⲧⲟⲩⲱϣ ⲉϫⲓ ϭⲟⲛⲥ ⲛⲁⲩ ϣⲁⲣⲉ ⲟⲩⲕⲱϩⲧ̄ ⲉⲓ ⲉⲃⲟⲗ ϩⲛ̄ ⲧⲟⲩⲧⲁⲡⲣⲟ'),
dict(key='L7', lost=22,
 construed={
  470: 'ⲛⲟⲩϫⲉ ⲙ̄ⲙ⟦ⲟϥ ⲉϩⲣⲁⲓ̈ ⲉⲡⲕⲁϩ⟧',
  471: '⟦ϫ⟧ⲉⲕⲁ⟦ⲁⲥ⟧ ⲉⲕ⟦ⲉⲛⲁⲩ ⲉⲣⲟϥ ⲉϥ⟧',
  472: '⟦ϩⲉ ϩⲱⲥ ⲉⲃ⟧ⲣ⟦ⲏϭⲉ ⲉⲃⲟⲗ ϩⲛ̄ ⲧⲡⲉ⟧',
  473: '⟦ϫ⟧ⲉ ⲛ̄ⲧⲉⲩⲛⲟⲩ ⟦ⲁⲩⲛⲟϫϥ̄ ⲉⲡⲉⲥⲏⲧ⟧',
 }, absorbed=[],
 block='ⲁⲩⲱ ⲁⲩⲛⲟϭ ⲙ̄ⲙⲁⲉⲓⲛ ⲟⲩⲱⲛϩ̄ ⲉⲃⲟⲗ ϩⲛ̄ ⲧⲡⲉ ⲟⲩⲥϩⲓⲙⲉ ⲉⲥϭⲟⲟⲗⲉ ⲙ̄ⲡⲣⲏ ⲁⲥϫⲡⲟ ⲛ̄ⲟⲩϣⲏⲣⲉ ⲛ̄ϩⲟⲟⲩⲧ ⲡⲁⲓ̈ ⲉⲧⲛⲁⲙⲟⲟⲛⲉ ⲛ̄ϩⲉⲑⲛⲟⲥ ⲧⲏⲣⲟⲩ ϩⲛ̄ ⲟⲩϭⲉⲣⲱⲃ ⲙ̄ⲡⲉⲛⲓⲡⲉ ⲁⲩⲱ ⲁⲩⲧⲱⲣⲡ̄ ⲙ̄ⲡⲉⲥϣⲏⲣⲉ ϣⲁ ⲡⲛⲟⲩⲧⲉ ⲙⲛ̄ ⲡⲉϥⲑⲣⲟⲛⲟⲥ ⲁⲩⲱ ⲁⲩⲡⲟⲗⲉⲙⲟⲥ ϣⲱⲡⲉ ϩⲛ̄ ⲧⲡⲉ ⲛ̄ⲁⲣⲭⲁⲅⲅⲉⲗⲟⲥ ⲉⲧⲣⲉⲩⲡⲟⲗⲉⲙⲉⲓ ⲙⲛ̄ ⲡⲇⲣⲁⲕⲱⲛ ⲁⲩⲱ ⲁⲡⲇⲣⲁⲕⲱⲛ ⲡⲟⲗⲉⲙⲉⲓ ⲙⲛ̄ ⲛⲉϥⲁⲅⲅⲉⲗⲟⲥ ⲁⲩⲱ ⲙ̄ⲡⲟⲩϭⲙ̄ϭⲟⲙ ⲟⲩⲇⲉ ⲙ̄ⲡⲟⲩϩⲉ ⲉⲡⲟⲩⲙⲁ ϫⲉ ϩⲛ̄ ⲧⲡⲉ ⲡⲛⲟϭ ⲇⲉ ⲛ̄ⲇⲣⲁⲕⲱⲛ ⲡϩⲟϥ ⲛ̄ϣⲟⲣⲡ̄ ⲡⲉⲧⲟⲩⲙⲟⲩⲧⲉ ⲉⲣⲟϥ ϫⲉ ⲡⲇⲓⲁⲃⲟⲗⲟⲥ ⲁⲩⲱ ⲡⲥⲁⲧⲁⲛⲁⲥ ⲡⲉⲧⲡⲗⲁⲛⲁ ⲛ̄ⲧⲟⲓⲕⲟⲩⲙⲉⲛⲏ ⲧⲏⲣⲥ̄ ⲡⲁⲓ̈ ⲉⲛⲧⲁ ⲡⲉϥⲥⲁⲧ ⲥⲱⲕ ⲙ̄ⲡⲙⲁϩϣⲟⲙⲛ̄ⲧ ⲛ̄ⲛ̄ⲥⲓⲟⲩ ⲛ̄ⲧⲡⲉ ⲁϥⲛⲟϫⲟⲩ ⲉϫⲙ̄ ⲡⲕⲁϩ ⲁⲩϯ ⲙ̄ⲡⲁⲣⲭⲓⲥⲧⲣⲁⲧⲏⲅⲟⲥ ⲙ̄ⲡⲧⲏⲣϥ̄ ⲉ'),
dict(key='L8', lost=22,
 construed={}, absorbed=[(475, 'ϩⲁⲡⲉⲥⲏⲧⲡ')],
 block='ⲁⲩⲱ ⲁⲓⲥⲱⲧⲙ̄ ⲉⲩⲛⲟϭ ⲛ̄ⲥⲙⲏ ϩⲛ̄ ⲧⲡⲉ ⲉⲥϫⲱ ⲙ̄ⲙⲟⲥ ϫⲉ ⲧⲉⲛⲟⲩ ⲁⲡⲟⲩϫⲁⲓ̈ ϣⲱⲡⲉ ⲙⲛ̄ ⲧⲙⲛ̄ⲧⲉⲣⲟ ⲙ̄ⲡⲉⲛⲛⲟⲩⲧⲉ ⲙⲛ̄ ⲧⲉⲝⲟⲩⲥⲓⲁ ⲙ̄ⲡⲉϥⲭ̄ⲥ̄ ϫⲉ ⲁⲩⲛⲟⲩϫⲉ ⲉⲃⲟⲗ ⲙ̄ⲡⲕⲁⲧⲏⲅⲟⲣⲟⲥ ⲛ̄ⲛⲉⲛⲥⲛⲏⲩ ⲡⲉⲧⲕⲁⲧⲏⲅⲟⲣⲉⲓ ⲙ̄ⲙⲟⲟⲩ ⲙ̄ⲡⲉⲙⲧⲟ ⲉⲃⲟⲗ ⲙ̄ⲡⲉⲛⲛⲟⲩⲧⲉ ⲙ̄ⲡⲉϩⲟⲟⲩ ⲙⲛ̄ ⲧⲉⲩϣⲏ ⲁⲩⲱ ⲛ̄ⲧⲟⲟⲩ ⲁⲩϫⲣⲟ ⲉⲣⲟϥ ⲉⲧⲃⲉ ⲡⲉⲥⲛⲟϥ ⲙ̄ⲡϩⲓⲉⲓⲃ ⲁⲩⲱ ⲉⲧⲃⲉ ⲡϣⲁϫⲉ ⲛ̄ⲧⲉⲩⲙⲛ̄ⲧⲙⲛ̄ⲧⲣⲉ ⲁⲩⲱ ⲙ̄ⲡⲟⲩⲙⲉⲣⲉ ⲧⲉⲩⲯⲩⲭⲏ ϣⲁ ⲡⲙⲟⲩ ⲉⲧⲃⲉ ⲡⲁⲓ̈ ⲉⲩⲫⲣⲁⲛⲉ ⲛ̄ⲙ̄ⲡⲏⲩⲉ ⲙⲛ̄ ⲛⲉⲧⲟⲩⲏϩ ⲛ̄ϩⲏⲧⲟⲩ ⲟⲩⲟⲓ ⲙ̄ⲡⲕⲁϩ ϫⲉ ⲁⲡⲇⲓⲁⲃⲟⲗⲟⲥ ⲉⲓ ⲉⲡⲉⲥⲏⲧ ϣⲁⲣⲱⲧⲛ̄ ⲉⲩⲛ̄ⲧⲁϥ ⲙ̄ⲙⲁⲩ ⲛ̄ⲟⲩⲛⲟϭ ⲛ̄ϭⲱⲛⲧ ⲉϥⲥⲟⲟⲩⲛ ϫⲉ ⲟⲩⲕⲟⲩⲓ̈ ⲡⲉ ⲡⲉϥⲟⲩⲟⲉⲓϣ ⲁⲩⲱ ⲛ̄ⲧⲉⲣⲉ ⲡⲇⲣⲁⲕⲱⲛ ⲛⲁⲩ ϫⲉ ⲁⲩⲛⲟϫϥ̄ ⲉⲡⲕⲁϩ ⲁϥⲡⲱⲧ ⲛ̄ⲥⲁ ⲧⲉⲥϩⲓⲙⲉ ⲛ̄ⲧⲁⲥϫⲡⲉ ⲡϣⲏⲣⲉ ⲛ̄ϩⲟⲟⲩⲧ ⲁⲩⲛⲟϫϥ̄'),
dict(key='L9', lost=26,
 construed={
  480: '⟦ⲁⲧⲉⲧⲛ̄ⲙⲟⲩⲣ⟧ⲙ̄ⲙⲟⲉⲓ: ⲁⲩⲱ',
 }, absorbed=[(478, 'ⲉⲧⲙⲡⲥⲁⲛⲧⲡⲉ')],
 block='ⲁⲩⲱ ⲛ̄ⲧⲉⲣⲓϫⲱⲕ ⲉⲃⲟⲗ ⲛ̄ⲧⲁⲙⲛ̄ⲧⲙⲛ̄ⲧⲣⲉ ⲁⲡⲑⲏⲣⲓⲟⲛ ⲉⲧⲛⲏⲩ ⲉϩⲣⲁⲓ̈ ϩⲛ̄ ⲡⲛⲟⲩⲛ ⲉⲓⲣⲉ ⲛ̄ⲟⲩⲡⲟⲗⲉⲙⲟⲥ ⲛⲙ̄ⲙⲁⲓ̈ ⲁⲩⲱ ⲁϥϫⲣⲟ ⲉⲣⲟⲓ̈ ⲁⲩⲱ ⲁϥⲟⲩⲱⲛ ⲛ̄ⲣⲱϥ ϩⲛ̄ ϩⲉⲛϫⲓⲟⲩⲁ ⲉϩⲟⲩⲛ ⲉⲡⲛⲟⲩⲧⲉ ⲉϫⲓⲟⲩⲁ ⲉⲡⲉϥⲣⲁⲛ ⲙⲛ̄ ⲧⲉϥⲥⲕⲏⲛⲏ ⲁⲩⲱ ⲁⲩϯ ⲛⲁϥ ⲛ̄ⲟⲩⲉⲝⲟⲩⲥⲓⲁ ⲉϫⲛ̄ ⲫⲩⲗⲏ ⲛⲓⲙ ⲁⲩⲱ ⲛ̄ⲧⲱⲧⲛ̄ ⲛ̄ⲁⲣⲭⲱⲛ ⲙ̄ⲡⲉⲓⲁⲓⲱⲛ ⲁⲧⲉⲧⲛ̄ⲉⲓ ⲉⲃⲟⲗ ϩⲱⲥ ⲉϫⲛ̄ ⲟⲩⲥⲟⲛⲉ ⲙⲛ̄ ϩⲉⲛⲥⲏϥⲉ ⲙⲛ̄ ϩⲉⲛϣⲉ ⲉⲧⲣⲉⲧⲛ̄ⲁⲙⲁϩⲧⲉ ⲙ̄ⲙⲟⲉⲓ ⲁⲩⲱ ⲁⲧⲉⲧⲛ̄ⲕⲁⲧⲏⲅⲟⲣⲉⲓ ⲙ̄ⲙⲟⲉⲓ ⲙ̄ⲡⲉⲙⲧⲟ ⲉⲃⲟⲗ ⲙ̄ⲡⲉⲧⲛ̄ⲛⲟⲩⲧⲉ ⲙ̄ⲡⲉϩⲟⲟⲩ ⲙⲛ̄ ⲧⲉⲩϣⲏ ⲁⲩⲱ ⲁⲧⲉⲧⲛ̄ⲧⲁⲁⲧ ⲉⲧⲟⲟⲧⲟⲩ ⲛ̄ⲛ̄ϩⲉⲑⲛⲟⲥ ⲁⲛⲟⲕ ⲇⲉ ⲡⲙⲛ̄ⲧⲣⲉ ⲙ̄ⲡⲓⲥⲧⲟⲥ ⲁⲩⲱ ⲙ̄ⲙⲉ ⲙ̄ⲡⲓⲣ̄ ⲛⲟⲃⲉ ⲟⲩⲇⲉ ⲙ̄ⲡⲟⲩϩⲉ ⲉⲩϭⲟⲗ ϩⲛ̄ ⲧⲁⲧⲁⲡⲣⲟ ⲉⲩⲥⲁϩⲟⲩ ⲙ̄ⲙⲟⲉⲓ ⲙ̄ⲡⲓⲥⲁϩⲟⲩ ⲉⲓϣⲡ̄ϩⲓⲥⲉ ⲙ̄ⲡⲓⲁⲡⲉⲓⲗⲉⲓ ⲁⲗⲗⲁ ⲁⲓⲧⲁⲁⲧ ⲉⲧⲟⲟⲧϥ̄ ⲙ̄ⲡⲉⲧⲕⲣⲓⲛⲉ ϩⲛ̄ ⲟⲩⲇⲓⲕⲁⲓⲟⲥⲩⲛⲏ ⲁⲩⲱ ⲁⲧⲉⲧⲛ̄ⲧⲁϥ ⲉϩⲟⲩⲛ ⲉⲡⲁϩⲟ ⲁⲩⲱ'),
dict(key='L10', lost=14,
 construed={
  492: '⟦ⲁⲩⲱ ⲁⲓⲃⲱⲕ⟧ ⲉϩⲣ⟦ⲁⲓ̈ ϩⲛ̄ ⲧϭⲏⲡⲉ⟧',
  493: '⟦ⲁⲩⲑⲉⲱⲣⲉⲓ ⲙ̄⟧ⲙⲟⲉ⟦ⲓ ⲛ̄ϭⲓ⟧',
 }, absorbed=[],
 block='ⲛⲁϫⲁϫⲉ ⲁⲩⲱ ⲁⲩⲛⲟϭ ⲛ̄ϩⲟⲧⲉ ϩⲉ ⲉϫⲛ̄ ⲛⲉⲧⲑⲉⲱⲣⲉⲓ ⲙ̄ⲙⲟⲉⲓ ⲁⲩⲱ ϩⲛ̄ ⲧⲉⲩⲛⲟⲩ ⲉⲧⲙ̄ⲙⲁⲩ ⲁⲩⲛⲟϭ ⲛ̄ⲕⲙ̄ⲧⲟ ϣⲱⲡⲉ ⲁⲩⲱ ⲁⲡⲙⲉϩⲙⲏⲧ ⲛ̄ⲧⲡⲟⲗⲓⲥ ϩⲉ ⲁⲩⲱ ⲁⲩⲙⲟⲩ ϩⲙ̄ ⲡⲕⲙ̄ⲧⲟ ⲛ̄ϭⲓ ⲥⲁϣϥ̄ ⲛ̄ϣⲟ ⲛ̄ⲣⲱⲙⲉ ⲁⲩⲱ ⲡⲕⲉⲥⲉⲉⲡⲉ ⲁⲩⲣ̄ϩⲟⲧⲉ ⲁⲩϯ ⲉⲟⲟⲩ ⲙ̄ⲡⲛⲟⲩⲧⲉ ⲛ̄ⲧⲡⲉ ⲁⲩⲱ ⲁⲧⲙⲛ̄ⲧⲉⲣⲟ ⲙ̄ⲡⲕⲟⲥⲙⲟⲥ ϣⲱⲡⲉ ⲙ̄ⲡⲉⲛϫⲟⲉⲓⲥ ⲙⲛ̄ ⲡⲉϥⲭ̄ⲥ̄ ⲁⲩⲱ ϥⲛⲁⲣ̄ⲣ̄ⲣⲟ ϣⲁ ⲉⲛⲉϩ ⲛ̄ⲉⲛⲉϩ ⲁⲩⲱ ⲁⲩⲉⲓ ϣⲁⲣⲟⲓ̈ ⲛ̄ϭⲓ ⲛ̄ⲥⲛⲏⲩ ⲉⲃⲟⲗ ϩⲛ̄ ⲛ̄ⲅⲉⲛⲉⲁ ⲙ̄ⲡⲱⲛϩ̄ ⲁⲩⲱ ⲁⲩ'),
dict(key='L11', lost=13,
 construed={
  509: '⟦ⲁⲩⲱ ⲡ⟧ϫⲟⲩ⟦ⲧ ⲁϥⲧⲟⲟⲩ ⲙ̄ⲡⲣⲉⲥ⟧-',
 }, absorbed=[],
 block='ⲃⲩⲧⲉⲣⲟⲥ ⲁⲩⲡⲁϩⲧⲟⲩ ⲁⲩⲟⲩⲱϣⲧ̄ ⲙ̄ⲡⲉⲙⲧⲟ ⲉⲃⲟⲗ ⲙ̄ⲡⲑⲣⲟⲛⲟⲥ ⲉⲩⲛ̄ⲧⲁⲩ ⲙ̄ⲙⲁⲩ ⲛ̄ϩⲉⲛⲫⲓⲁⲗⲏ ⲛ̄ⲛⲟⲩⲃ ⲉⲩⲙⲉϩ ⲛ̄ⲑⲩⲙⲓⲁⲙⲁ ⲉⲧⲉ ⲛⲁⲓ̈ ⲛⲉ ⲛ̄ϣⲗⲏⲗ ⲛ̄ⲛⲉⲧⲟⲩⲁⲁⲃ ⲁⲩⲱ ⲁⲕⲉⲁⲅⲅⲉⲗⲟⲥ ⲁϩⲉⲣⲁⲧϥ̄ ⲉϫⲙ̄ ⲡⲉⲑⲩⲥⲓⲁⲥⲧⲏⲣⲓⲟⲛ ⲁⲩⲱ ⲁⲡⲕⲁⲡⲛⲟⲥ ⲙ̄ⲡⲑⲩⲙⲓⲁⲙⲁ ⲃⲱⲕ ⲉϩⲣⲁⲓ̈ ⲙⲛ̄ ⲛ̄ϣⲗⲏⲗ ⲙ̄ⲡⲉⲙⲧⲟ ⲉⲃⲟⲗ ⲙ̄ⲡⲛⲟⲩⲧⲉ ⲛⲁⲓⲁⲧϥ̄ ⲙ̄ⲡⲉⲧⲣⲟⲉⲓⲥ ⲁⲩⲱ ⲉϥϭⲱ ϩⲛ̄ ⲧϩⲩⲡⲟⲙⲟⲛⲏ ⲙⲛ̄ ⲛ̄ϣⲗⲏⲗ ⲙ̄ⲙⲏⲛⲉ ⲙ̄ⲡⲉϩⲟⲟⲩ ⲙⲛ̄ ⲧⲉⲩϣⲏ ⲁⲩⲱ'),
]

def run():
    S = seat_lines(); rows = []
    for f in FIT:
        lines = []
        for n, p in f['construed'].items():
            got, want = proposed_surviving(p), surviving(S[n])
            assert got == want, (f['key'], n, got, want)
            tot = nlet(re.sub(r'[⟦⟧]', '', p)); lines.append((n, S[n], p, tot, supplied(p)))
        absorbed = 0.0
        for n, kept in f['absorbed']:
            k = nlet(kept) if kept else nlet(surviving(S[n]))
            absorbed += max(W - k, 0)
        cap = f['lost'] * W + absorbed
        have = nlet(f['block'])
        rows.append(dict(key=f['key'], lost=f['lost'], absorbed=round(absorbed, 1), cap=round(cap), have=have,
                         lines_have=round((have - absorbed) / W, 1), diff=round((have - cap) / W, 1), construed=lines))
    return rows

if __name__ == '__main__':
    for r in run():
        print(r['key'], 'lost', r['lost'], 'cap', r['cap'], 'have', r['have'], 'lines-equiv', r['lines_have'], 'diff(lines)', r['diff'])
        for n, s, p, tot, sup in r['construed']:
            print('   ', n, tot, '|', s, '=>', p)

# The first fit: stage 3's Greek put into Coptic before any recomposition (lines short (-) or over (+)).
# L3 is corrected for the l. 146 words the first run counted twice.
FIRST = {'L1': -4.5, 'L2': -5.0, 'L3': -9.0, 'L4': -5.2, 'L5': -5.4, 'L6': -3.9, 'L7': -7.2, 'L8': -8.6, 'L9': -15.1, 'L10': -6.1, 'L11': -4.3}

def calibration():
    import melchizedek_runs as R
    S = seat_lines(); out = []
    for r in R.RUNS:
        a, b = r['lines']; cl = 0
        for n in range(a, b + 1):
            l = S.get(n, '')
            if '&(' in l: continue
            cl += nlet(re.sub(r'&`(\d+)\+?-?\$', lambda m: '.' * int(m.group(1)), l))
        g = re.sub(r'\{[^}]*\}', '', r['g']); g = re.sub(r'[\[\]⟦⟧*ᴿ…]', '', g)
        w = len([x for x in g.split() if re.search(r'[α-ωἀ-ῼ]', x)])
        out.append((r['n'], a, b, cl, w, r['g'].count('…')))
    return out

HEAD13 = r'''
## 13. The Coptic fit of the long fills (stage 6)

Lee Sharks, 12:58: "lets fit the proposed coptic wording and recompose the long fills".

**What it does.** For each long loss, Sahidic wording is proposed for the fill and laid against the seat (`melchizedek_coptic.py`):
- The broken lines on either side are construed one at a time. Every letter that stands keeps its place, and the instrument checks that the letters outside the supplied brackets are the seat's own, in order.
- The lost lines take the rest as one block.
- A lost line counts 18.56 letters: the mean of the 226 seat lines that are complete or completed by the editors (sd 1.82, range 10–24). A broken line that is not construed counts its open space, and its letters are reported as unused.

**What it can and cannot see.** It sees length and the edge letters. The Coptic is TACHYON's, proposed for this test in ordinary Sahidic, and it is not an edition of the lost text. Whether the codex would have said it so is not tested.

The fit covers the long losses only. The fills inside the broken lines of the short gaps (§5) were sized by the same count and are not yet fitted; they are next.

**The count was wrong.** Stage 3 sized the fills at two and a half Greek words to a Coptic line (§6). ChatGPT called that a rough proxy (§12.1, ChatGPT 4).

The text's own runs measure it. The best-kept runs (1, 6, 12, 16) give 4.5–5.0 Coptic letters to a Greek word; runs with many gaps run higher, because their lacunae count as letters with no Greek beside them. So a line carries about four Greek words.

Stage 3's fills, put into Coptic before any change, came out short in all eleven places. The shortfalls ran from 3.9 to 15.1 lines, 74 lines in all against 188 lost: about two fifths of the space. The recomposed fills fit within a line in all eleven.
'''

def render():
    S = seat_lines(); R = run()
    out = [HEAD13.strip()]
    cal = ["| Run | Lines | Coptic letters | Greek words | Gaps | Letters a word |", "|---|---|---|---|---|---|"]
    for n, a, b, cl, w, gaps in calibration():
        cal.append(f"| {n} | {a}–{b} | {cl} | {w} | {gaps} | {cl / max(w, 1):.2f} |")
    out.append("**The calibration, run by run.** Letters are counted with the editors' restorations and their counted gaps; words are the run's Greek outside the marks for lost text.\n\n" + "\n".join(cal))
    t = ["| Join | Lost lines | Space (letters) | Stage 3 in Coptic (lines) | Recomposed (letters) | Recomposed (lines) | Edge lines construed |", "|---|---|---|---|---|---|---|"]
    for r in R:
        t.append(f"| {r['key']} | ±{r['lost']} | {r['cap']} | {FIRST[r['key']]:+.1f} | {r['have']} | {r['diff']:+.1f} | {', '.join(str(x[0]) for x in r['construed']) or '–'} |")
    out.append("**The fit.** Space is the lost lines at 18.56 letters, plus the open space of any broken line not construed. The last but one column is the recomposed block against that space, in lines.\n\n" + "\n".join(t))
    out.append('''**What the fit changed.**
- *Edge letters now used:*
  - ⲗⲟ (l. 67), the Word of God;
  - ⲛ̄ⲣⲙ̄, ⲙⲛ̄, ⲙⲟⲟ[ⲩⲧ] ⲛ̄- (ll. 69–71);
  - ⲟⲩ and ⲛⲁⲩ (ll. 80–81);
  - ⲕⲟⲥⲙⲟⲥ, ⲛⲟⲙⲟⲥ, ⲉⲧⲛⲏⲩ (ll. 152–154);
  - ⲉⲩ- (l. 164); ⲁⲓⲧ-, ϩⲓⲧⲟⲟⲧ-, ⲛ̄ⲧⲉ ⲡ- (ll. 167–169);
  - ⲇⲉ and -ⲉ (ll. 231–232);
  - ⲉϩⲣⲁⲓ̈ and ⲙ̄ⲙⲟⲉⲓ (ll. 492–493);
  - ⲣ (l. 472), ⲉⲃⲣⲏϭⲉ, 'lightning';
  - ϫⲟⲩ (l. 509).
- *Readings corrected:*
  - ⲛ̄ⲣⲙ̄ (l. 69) is a construct, not ⲛ̄ⲣⲱⲙⲉ (L1).
  - The seal speaks Rev 10:4's own words (L5).
  - The participles after l. 511 are third person, so the fill ends on 'blessed is the one who keeps watch' (L11).
- *Supplied, compatible with the letters:* the ascent at ll. 492–493 (L10, Rev 11:12). The letters admit it under the proposed completion; the cloud, the enemies and the first person's going up are all supplied.
- *Still unused:*
  - ll. 147–150;
  - ll. 161 and 163;
  - ll. 242–245, where ⲛⲉⲛⲧⲁⲩ- is affirmative against Rev 14:4's negative. This is the weakest bound, and the join is declared unresolved (L6; §14.5);
  - the ⲡ of l. 475;
  - ⲧⲉ…ⲗ ⲛ̄ⲛⲟⲩ (l. 504);
  - 'thirteen' (l. 468).
- *The share of fills.* The long fills grew by about two fifths, so more of the letter is supplied than v0.6 said (MELCHIZEDEK-LETTER, proportions). The added matter keeps each fill's course in Revelation and rule R's order, and adds no new source.''')
    for f, r in zip(FIT, R):
        blk = [f"### {f['key']}"]
        if r['construed']:
            rows = ["| Line | Seat | Proposed (supplied in ⟦ ⟧) | Letters |", "|---|---|---|---|"]
            for n, s, p, tot, sup in r['construed']:
                rows.append(f"| {n} | `{s}` | {p} | {tot} |")
            blk.append("\n".join(rows))
        if f['absorbed']:
            blk.append("Not construed, counted as open space: " + "; ".join(f"l. {n} `{S[n]}`" for n, _ in f['absorbed']) + ".")
        blk.append(f"**The lost lines (±{f['lost']}), {r['have']} letters, {r['lines_have']} lines:**\n\n> " + f['block'])
        out.append("\n\n".join(blk))
    return "\n\n".join(out)
