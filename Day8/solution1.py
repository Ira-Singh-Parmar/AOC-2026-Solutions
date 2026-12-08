seed = "snfmqphd"
password_start = 1679
password_length = 16

s = seed

n = 1
while len(s) < password_start + password_length - 1:
    chunk = s[n-1:n-1+n]
    s += chunk[::-1]
    n += 1

password = s[password_start-1:password_start-1+password_length]

print(password)
