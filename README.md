![License](https://img.shields.io/github/license/jianyema7/one-spreadsheet-formula)
![Last commit](https://img.shields.io/github/last-commit/jianyema7/one-spreadsheet-formula)
![Top language](https://img.shields.io/github/languages/top/jianyema7/one-spreadsheet-formula)

# One formula that replaces my weekly pivot table

One formula that turns a raw sales list into a ranked summary, replacing the pivot table I used to rebuild every week.

The problem: every Monday I paste the week's orders into column A (one product name per row, hundreds of rows, blanks mixed in). I need a clean summary: each product once, how many times it sold, ranked from best seller down. Doing it by hand meant sorting, removing duplicates, then a COUNTIF column, then sorting again. This single formula does all of it and updates itself when new rows are pasted:

```
=LET(d,UNIQUE(FILTER(A2:A1000,A2:A1000<>"")),SORT(HSTACK(d,COUNTIF(A2:A1000,d)),2,-1))
```

Example input in A2:A9: Apple, Banana, Apple, (blank), Orange, Banana, Apple, Orange.
The formula spills exactly this, no helper columns:

Apple | 3
Banana | 2
Orange | 2

How it works: FILTER drops the blanks, UNIQUE keeps each product once, COUNTIF counts every product against the full list in one pass, HSTACK puts name and count side by side, and SORT ranks by count descending. LET just names the unique list so it is written once.

To use it: paste your raw list in column A starting at A2, put the formula in any empty cell, done. Works in Microsoft 365 Excel. When next week's orders arrive, paste them over column A and the summary is already correct. That is the hour I used to spend rebuilding the same pivot table, saved every single week.
