from fractions import Fraction
path = "input"


with open(path,'r') as f:
    text = f.readlines()


inpt = [line.strip() for line in text]

# print(inpt)

known = {}
rules = []

for line in inpt:
    if not line:
        continue
    else:
        tokens= line.split(' ')
        # print(tokens)
        loc_name = tokens[0]
    
        rule = tokens[2]
        if rule == 'at':
            value = tokens[3].split(',')
            x,y = int(value[0]),int(value[1])
            known[loc_name] = (x,y)

        elif rule == 'between':
            rules.append((rule,loc_name,tokens[3],tokens[5]))
        
        elif tokens[3] == 'from':
            value = tokens[2].split(',')
            dx,dy = int(value[0]),int(value[1])

            rules.append((tokens[3],loc_name,dx,dy,tokens[4]))

print(rules)



comp_vars = {"X"}
comp_rules = []
used = [False] * len(rules)

added = True
while added:
    added = False
    for i, rule in enumerate(rules):
        if used[i]:
            continue
        nodes = [rule[1], rule[4]] if rule[0] == "from" else [rule[1], rule[2], rule[3]]
        unknowns = [n for n in nodes if n not in known]
        if any(u in comp_vars for u in unknowns):
            used[i] = True
            comp_rules.append(rule)
            comp_vars.update(unknowns)
            added = True

var_list = sorted(comp_vars)
idx = {name: i for i, name in enumerate(var_list)}
n_vars = len(var_list)
print(f"Component around X: {n_vars} variables, {len(comp_rules)} equations")


matrix = []
for rule in comp_rules:
    row = [Fraction(0)] * (n_vars + 2)
    if rule[0] == "from":
        _, dest, dx, dy, src = rule
        rhs_x, rhs_y = Fraction(dx), Fraction(dy)
        for name, coeff in [(dest, 1), (src, -1)]:
            if name in known:
                rhs_x -= coeff * known[name][0]
                rhs_y -= coeff * known[name][1]
            else:
                row[idx[name]] += coeff
    elif rule[0] == "between":
        _, mid, a, b = rule
        rhs_x, rhs_y = Fraction(0), Fraction(0)
        for name, coeff in [(mid, 2), (a, -1), (b, -1)]:
            if name in known:
                rhs_x -= coeff * known[name][0]
                rhs_y -= coeff * known[name][1]
            else:
                row[idx[name]] += coeff
    row[n_vars] = rhs_x
    row[n_vars + 1] = rhs_y
    matrix.append(row)

pivot_row = 0
for col in range(n_vars):
    pivot = next((r for r in range(pivot_row, len(matrix)) if matrix[r][col] != 0), None)
    if pivot is None:
        continue
    matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
    div = matrix[pivot_row][col]
    matrix[pivot_row] = [val / div for val in matrix[pivot_row]]
    for r in range(len(matrix)):
        if r != pivot_row and matrix[r][col] != 0:
            factor = matrix[r][col]
            matrix[r] = [matrix[r][c] - factor * matrix[pivot_row][c] for c in range(n_vars + 2)]
    pivot_row += 1

x_col = idx["X"]
for row in matrix:
    if row[x_col] == 1 and all(row[c] == 0 for c in range(n_vars) if c != x_col):
        print(f"X coordinates: {row[n_vars]},{row[n_vars + 1]}")
        break