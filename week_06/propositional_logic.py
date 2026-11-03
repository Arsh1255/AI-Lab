"""Program 7: Propositional Logic: Truth-Table Entailment."""

from itertools import product

def kb(a, b, c):
    return (a or c) and (b or not c)

def entails(query):
    return all(not kb(a, b, c) or query(a, b, c)
               for a, b, c in product((False, True), repeat=3))

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    print('KB = (A OR C) AND (B OR NOT C)')
    print('Query alpha = A OR B')
    print('A B C | A|C B|~C | KB | alpha')
    print('-' * 33)
    for a, b, c in product((False, True), repeat=3):
        left, right = a or c, b or not c
        print(f'{int(a)} {int(b)} {int(c)} |  {int(left)}    '
              f'{int(right)}  |  {int(kb(a,b,c))} |   {int(a or b)}')
    print('KB entails alpha:', entails(lambda a, b, c: a or b))
    print('KB entails A:', entails(lambda a, b, c: a))
