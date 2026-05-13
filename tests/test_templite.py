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

def test_multiple_lines():
    assert substitute(
        {
            'GATE_PW': 'Fidelio',
            'CRM114_PREFIX_CODE': 'OPE',
        },
        r"""CRM114_prefix = '{% CRM114_PREFIX_CODE %}'
admittance_password = '{% GATE_PW %}'"""
    ) == r"""CRM114_prefix = 'OPE'
admittance_password = 'Fidelio'"""
