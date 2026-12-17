dict1 = {'a': 10, 'b': 20}
dict2 = {'b': 30, 'c': 40}

def merge(d1, d2):
    return {**d1, **d2}

print(merge(dict1, dict2))
