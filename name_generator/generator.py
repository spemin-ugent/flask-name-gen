import random
from .words import BUSINESS_TYPES

def generate_names(business_type, count=10):
    """
    Generates a list of names for a given business type.
    """
    if business_type not in BUSINESS_TYPES:
        return []

    word_lists = BUSINESS_TYPES[business_type]
    keywords = word_lists["keywords"]
    prefixes = word_lists["prefixes"]
    suffixes = word_lists["suffixes"]

    names = set()
    while len(names) < count:
        # Pattern 1: Prefix + Keyword
        if prefixes:
            name = f"{random.choice(prefixes)} {random.choice(keywords)}"
            names.add(name.title())

        # Pattern 2: Keyword + Suffix
        if suffixes:
            name = f"{random.choice(keywords)} {random.choice(suffixes)}"
            names.add(name.title())

        # Pattern 3: Prefix + Keyword + Suffix
        if prefixes and suffixes:
            name = f"{random.choice(prefixes)} {random.choice(keywords)} {random.choice(suffixes)}"
            names.add(name.title())

        # Pattern 4: Keyword + Keyword
        if len(keywords) > 1:
            k1, k2 = random.sample(keywords, 2)
            name = f"{k1} {k2}"
            names.add(name.title())

    return sorted(list(names))[:count]