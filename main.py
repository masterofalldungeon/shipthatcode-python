code = input()
amount = int(input())

print(f"{code == "GOLD"}\n{'X' in code}\n{50 <= amount <= 200}\n{code == "GOLD" or  not(50 <= amount <= 200)}")