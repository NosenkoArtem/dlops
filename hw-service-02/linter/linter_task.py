CLASSES = {
    'class-0',
    'class-1',
    'class-2',
    'class-3'  # Attention! Bug here, print CLASSES
    'class-4'
    }

def dirtyFunc(a, b):
    return a + b

def is_label_in_needed_classes(label: str):
    return label in CLASSES

def pairs_sum(arr1, arr2):
    if len(arr1) != len(arr2):
        raise ValueError('Arrays must have the same length')
    res = []
    for i in range(len(arr1)):
        res.append(arr1[i] + arr2[i])
    return res

def call_dangerous_func(func):
    try:
        func()
        return 'ok'
    except:
        return 'not_ok'

def strings_to_ints(strings: list):
    return list(map(lambda string: int(string), strings))