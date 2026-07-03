CLASSES = frozenset(
    (
        'class-0',
        'class-1',
        'class-2',
        'class-3',
        'class-4',
    ),
)


def dirty_func(a, b):
    return a + b


def is_label_in_needed_classes(label: str):
    return label in CLASSES


def pairs_sum(arr1, arr2):
    if len(arr1) != len(arr2):
        raise ValueError('Arrays must have the same length')
    return [elem1 + elem2 for elem1, elem2 in zip(arr1, arr2)]


def call_dangerous_func(func):
    try:
        func()
    except Exception:
        return 'not_ok'
    return 'ok'


def strings_to_ints(strings: list):
    return [int(string) for string in strings]
