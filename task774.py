import re
with open("input.txt", "w", encoding="utf-8") as f:
    f.write("sddret1996@gmail.com\nprotuas@yahoo.com\ngendalf15@gmail.com")

def parse_emails(filename):
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()
    print(re.findall(r"(\w+)@(\w+)\.com", content))

parse_emails("input.txt")