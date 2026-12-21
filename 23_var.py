s = input("Введите скобки: ")
n = len(s)
a = []
ok = True

for i in s:
    if i in "([{":
        a.append(i)
    elif i in ")]}":
        if not a or a.pop() + i not in ["()", "[]", "{}"]:
            ok = False
            break

if ok and not a:
    print("Сбалансированы")
else:
    print("Не сбалансированы")
