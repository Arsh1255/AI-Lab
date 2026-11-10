"""Program 8: Unification in First-Order Logic."""

def variable(term):
    return isinstance(term, str) and term.startswith('?')

def substitute(term, theta):
    if variable(term) and term in theta:
        return substitute(theta[term], theta)
    if isinstance(term, tuple):
        return (term[0], *(substitute(x, theta) for x in term[1:]))
    return term

def occurs(var, term, theta):
    term = substitute(term, theta)
    return var == term or (isinstance(term, tuple) and
                          any(occurs(var, x, theta) for x in term[1:]))

def unify(left, right, theta=None):
    theta = {} if theta is None else dict(theta)
    left, right = substitute(left, theta), substitute(right, theta)
    if left == right:
        return theta
    if variable(left):
        if occurs(left, right, theta):
            return None
        theta[left] = right
    elif variable(right):
        return unify(right, left, theta)
    elif isinstance(left, tuple) and isinstance(right, tuple):
        if len(left) != len(right) or left[0] != right[0]:
            return None
        for x, y in zip(left[1:], right[1:]):
            theta = unify(x, y, theta)
            if theta is None:
                return None
    else:
        return None
    return {key: substitute(value, theta) for key, value in theta.items()}

if __name__ == '__main__':
    print('Abdul Khadar D Jamadar | USN: 1BM24CS005 | 5F')
    examples = [
        (('f', '?x', ('g', '?y')), ('f', 'B', ('g', 'A'))),
        (('P', '?x', '?x'), ('P', 'A', 'B')),
        ('?x', ('f', '?x')),
    ]
    for left, right in examples:
        print('Unify:', left, 'with', right)
        result = unify(left, right)
        print('MGU:' if result is not None else 'FAILURE',
              result if result is not None else '(not unifiable)')
