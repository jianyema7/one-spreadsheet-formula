# One formula that replaces my weekly pivot table
# Paste your raw list in column A (from A2), then put this in any empty cell:
FORMULA = '=LET(d,UNIQUE(FILTER(A2:A1000,A2:A1000<>"")),SORT(HSTACK(d,COUNTIF(A2:A1000,d)),2,-1))'
print(FORMULA)




