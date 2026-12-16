with open("input.txt", "w", encoding="utf-8") as f:
    f.write("5\n1 1 0 1 0")

with open("input.txt", "r", encoding="utf-8") as fin:
    lines = fin.read().splitlines()

days_str = "".join(lines[1].split())
weeks = [len(group) for group in days_str.split("0") if group]

with open("output.txt", "w", encoding="utf-8") as fout:
    fout.write(f"{len(weeks)}\n")
    fout.write(" ".join(map(str, weeks)))

with open("output.txt", "r", encoding="utf-8") as f:
    print(f.read())