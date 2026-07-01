import pytest
from slugify import slugify

def test_slugify():
    assert slugify('Hello, World!') == 'hello-world'
    assert slugify('  Hello, World!  ') == 'hello-world'
    assert slugify('a__b--c') == 'a-b-c'
    assert slugify('') == ''
    assert slugify('   ') == ''
    assert slugify('Foo123Bar') == 'foo123bar'
