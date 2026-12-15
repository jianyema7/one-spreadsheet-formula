# One formula that replaces my weekly pivot table
#
# The entry: one Microsoft 365 Excel formula that turns a raw sales list
# (product names in A2:A1000, blanks mixed in) into a ranked summary:
# each product once, its count, best seller first. No helper columns,
# no pivot table to rebuild every Monday.
FORMULA = '=LET(d,UNIQUE(FILTER(A2:A1000,A2:A1000<>"")),SORT(HSTACK(d,COUNTIF(A2:A1000,d)),2,-1))'


def ranked_summary(rows):
    """Mirror of the formula, for checking the example below.

    FILTER drops blanks, UNIQUE keeps each product once, COUNTIF counts
    every product against the full list, SORT ranks by count descending.
    """
    counts = {}
    for name in rows:
        name = name.strip()
        if not name:
            continue
        counts[name] = counts.get(name, 0) + 1
    # Ties keep first-seen order, like SORT on the count column alone.
    return sorted(counts.items(), key=lambda item: -item[1])


if __name__ == "__main__":
    print(FORMULA)
    example = ["Apple", "Banana", "Apple", "", "Orange", "Banana", "Apple", "Orange"]
    for product, count in ranked_summary(example):
        print(f"{product} | {count}")
