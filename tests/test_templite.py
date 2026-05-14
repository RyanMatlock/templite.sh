import pytest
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

def test_ensure_substitution_doesnt_clobber_key():
    assert substitute(
        {
            'PRIVATE_KEY': '16212c770443dca6',
        },
        r'PRIVATE_KEY={%PRIVATE_KEY%}'
    ) == 'PRIVATE_KEY=16212c770443dca6'

@pytest.mark.skip(reason = "Non-critical feature, but fix it eventually.")
def test_delimiters_with_pipe_character():
    assert substitute(
        {'SECRET_VALUE': 'pass1234'},
        r'foo = <|SECRET_VALUE|>',
        delim_begin='<|',
        delim_end='|>'
    ) == 'foo = pass1234'

def test_delimiters_with_exclamation_marks():
    assert substitute(
        {'SECRET_VALUE': 'pass1234'},
        r'foo = <!SECRET_VALUE!>',
        delim_begin='<!',
        delim_end='!>'
    ) == 'foo = pass1234'

def test_delimiters_with_identical_begin_and_end():
    assert substitute(
        {'SECRET_VALUE': 'pass1234'},
        r'foo=!!SECRET_VALUE!!',
        delim_begin='!!',
        delim_end='!!'
    ) == 'foo=pass1234'
