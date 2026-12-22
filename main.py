string = input()
if len(string) < 2:
    print(string)
else:
    print(string[-1] + string[1:-1] + string[0])