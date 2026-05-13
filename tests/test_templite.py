from templite import substitute

def test_basic_substitution():
    assert substitute(
        {'SECRET_VALUE': 'pass1234'},
        r'foo = {% SECRET_VALUE %}'
    ) == 'foo = pass1234'

def test_substitution_with_alt_delimiters():
    assert substitute(
        {'SECRET_VALUE': 'pass1234'},
        r'foo = <<SECRET_VALUE>>',
        delim_begin='<<',
        delim_end='>>'
    ) == 'foo = pass1234'
