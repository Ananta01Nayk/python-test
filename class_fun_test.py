import fun_test

def test_add():
    assert fun_test.add(2,3)==5
    assert fun_test.add(3,3)==6

def test_sub():
    assert fun_test.sub(4,2)==2
    assert fun_test.sub(5,2)==3