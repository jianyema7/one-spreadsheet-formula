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
    import os

    lines = [
        "One formula that replaces my weekly pivot table",
        "",
        "Paste your raw list in column A starting at A2 (one product per row,",
        "blanks are fine), then put this Microsoft 365 Excel formula in any",
        "empty cell:",
        "",
        FORMULA,
        "",
        "Example input in A2:A9: Apple, Banana, Apple, (blank), Orange,",
        "Banana, Apple, Orange. The formula spills exactly this, ranked",
        "best seller first, no helper columns:",
        "",
    ]
    example = ["Apple", "Banana", "Apple", "", "Orange", "Banana", "Apple", "Orange"]
    for product, count in ranked_summary(example):
        lines.append(f"{product} | {count}")
    lines += [
        "",
        "How it works: FILTER drops the blanks, UNIQUE keeps each product",
        "once, COUNTIF counts every product against the full list in one",
        "pass, HSTACK puts name and count side by side, SORT ranks by count",
        "descending, and LET names the unique list so it is written once.",
        "Ties keep first-appearance order. Widen A2:A1000 if a week brings",
        "more than a thousand orders; nothing else changes. When next",
        "week's orders arrive, paste them over column A and the summary is",
        "already correct - that is the hour a week the pivot table took.",
    ]
    text = "\n".join(lines) + "\n"
    print(text, end="")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w") as handle:
            handle.write(text)
    except OSError:
        pass
