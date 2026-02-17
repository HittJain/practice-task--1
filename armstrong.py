def is_armstrong(num):
    digits = str(num)
    power = len(digits)
    return num == sum(int(d)**power for d in digits)

odd_armstrongs = []
n = 1
while len(odd_armstrongs) < 7:
    if n % 2 == 1 and is_armstrong(n):
        odd_armstrongs.append(n)
    n += 1

print("First 7 odd Armstrong numbers:", odd_armstrongs)
