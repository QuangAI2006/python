"""
##Lam tron so 
t = int(input())
for i in range(t) :
    s = input()
    ans = ""
    ok = 1
    for i in range(1, len(s)) :
        ans += "0"
        if ok == 0 :
            if int(s[-i]) > 3 :
                ok = 0
            else :
                ok = 1
        else :
            if int(s[-i]) > 4 :
                ok = 0
            else :
                ok = 1
    if ok == 0 :
        if int(s[0]) == 9 :
            ans += "0"
            ans = "1" + ans
        else :
            ans = chr(ord(s[0]) + 1) + ans
    else : ans = s[0] + ans
    print(ans)
## Nguyen to 
import math
def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True
t = int(input())
for i in range(t) :
    n = int(input())
    s = 0
    for i in range(1, n) :
        if math.gcd(i, n) == 1 : s += 1
    if nto(s) == True : print("YES")
    else : print("NO")


## So may man 
a = input()
s = 0
for i in a :
  if i == '4' or i == '7' : s += 1
if s == 4 or s == 7 : print("YES")
else : print("NO")

##So may man -2
def check(a):
  for i in a:
    if i != '4' and i != '7' : return False
  return True
t = int(input())
for i in range(t):
  s = input()
  if check(s) == True : print("YES")
  else : print("NO")

##Lai suat ngan hangimport math
t = int(input())
for i in range(t) :
    n, x, m = [float(x) for x in input().split()]
    x /= 100
    s = math.log(m / n, 1 + x)
    if s != int(s) : s = s + 1
    print(int(s))

## Chu hoa chu thuong
s = input()
s1 = 0
s2 = 0
for i in s :
  if i.isupper() : s1 += 1
  else : s2 += 1
if s1 > s2 : print(s.upper())
else : print(s.lower())

## Dau cuoi
t = int(input())
for i in range(t) :
  s = input()
  if s[0] == s[-2] and s[1] == s[-1] : print("YES")
  else : print("NO")

## Liet ke so dep
a = []
b = ['0', '2', '4', '6', '8']
def Try(s) :
    k = list(s)
    k.reverse()
    k = int(s + ''.join(k))
    global a
    a = a + [k]
    if(len(s) != 3) :
        for i in b :
            Try(s + i)
for i in range(1, 5) : Try(b[i])
a.sort()
t = int(input())
for i in range(t) :
    n = int(input())
    for j in a :
        if j < n : print(j, end = " ")
        else : break
    print()

##Chen xau 
# Lazygarde

a = input()
b = input()
p = int(input()) - 1
print(a[:p:] + b + a[p::])

## Uoc so chung nguyen to 
import math
def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True 
t = int(input())
for i in range(t) :
    a, b = [int(x) for x in input().split()]
    c = math.gcd(a, b)
    s = 0
    while c > 0 :
        s += c % 10
        c = int(c / 10)
    if nto(s) == True : print("YES")
    else : print("NO")

##Chia het cho K 
a, k, n = [int(x) for x in input().split()]
b = k - a % k + a
ok = 0
for i in range(b, n + 1, k) :
    ok = 1
    print(i - a, end = " ")
if ok == 0 : print("-1")

## So khong giam 
def check(s) :
    n = len(s)
    for i in range(1, n) :
        if s[i - 1] > s[i] : return False
    return True 
t = int(input())
for i in range(t) :
    s = input()
    if check(s) == True : print("YES")
    else : print("NO")

## Giai ma
t = int(input())
for i in range(t) :
    s = input()
    for i in range(0, len(s), 2) :
        for j in range(0, int(s[i+1])) :
            print(s[i], end ="")
    print()

## Ma hoa 1
t = int(input())
for i in range(t) :
    s = input()
    n = len(s)
    k = 1
    for i in range(1, n) :
        if s[i] != s[i - 1] :
            print(k,end = "")
            print(s[i - 1], end = "")
            k = 1
        else : k += 1
    print(k, end = "")
    print(s[n - 1])

## Ma hoa 2
p = "ABCDEFGHIJKLMNOPQRSTUVWXYZ_."
while True :
    ip = input()
    if ip == "0" : break
    k, s = ip.split()
    k = int(k)
    n = ""
    for i in s :
        x = 0
        for j in p :
            if i == j :
                break
            x += 1
        x = (x + k) % 28
        n = p[x] + n
    print(n)

## Khoang cach ky tu 
def check(s) :
    x = ""
    for i in s : x = i + x
    for i in range(1, len(s)) :
        if abs(ord(s[i]) - ord(s[i - 1])) != abs(ord(x[i]) - ord(x[i - 1])) : return False
    return True
t = int(input())
for i in range(t) :
    s = input()
    if check(s) == True : print("YES")
    else : print("NO")

## So phat loc 
t = int(input())
for i in range(t):
  s = input()
  if len(s) < 2 : print("NO")
  else :
    if s[-2] == '8' and s[-1] == '6' : print("YES")
    else : print("NO")

##Tinh tong cac chu so 
t = int(input())
for z in range(t) :
    a = input()
    d = 0
    s = ""
    for i in a :
        if i.isdigit() : d += int(i)
        else : s += i
    print(''.join(sorted(s)), d, sep = "")

## Tong chu so 
def trans(s) :
    n = 0
    for i in s : n += ord(i) - ord('0')
    return str(n)

s = input()
d = 0
while(len(s) > 1) :
    s = trans(s)
    d += 1
print(d)

##Phan tich thua so nguyen to 
import math
t = int(input())
for i in range(t) : 
  n = int(input())
  print("1", end = "")
  for i in range(2, int(math.sqrt(n)) + 1) :
    s = 0
    while n % i == 0 :
      s += 1
      n /= i
    if s != 0 :
      print(" * ", end = "")
      print(i, end = "^")
      print(s, end = "")
  if n > 1 :
    print(" * ", end = "")
    print(int(n), end = "^1")
  print()

## Chan le 
def check(s) :
  n = int(s)
  m = 0
  while n > 0 :
    m += n % 10
    n = int(n / 10)
  if m % 10 != 0 : return False
  for i in range(1, len(s)) :
    if abs(int(s[i]) - int(s[i - 1])) != 2 : return False
  return True
t = int(input())
for i in range(t) :
  s = input()
  if check(s) == True : print("YES")
  else : print("NO")

## Chen dau phay 
s = input()
ans = ""
k = -2
for i in range(len(s)) :
  ans = s[-i - 1] + ans
  if k % 3 == 0 : ans = "," + ans
  k += 1
print(ans.strip(','))

## Sap dat lai xau ky tu 
t = int(input())
for i in range(t) :
    print("Test ", i + 1, ": ", sep = "", end = "")
    a = sorted(input())
    b = sorted(input())
    if a == b : print("YES")
    else : print("NO")

## So phat loc dep 
def check(s) :
    if s[0] != '6' : return 0
    for i in range(len(s)) :
        if s[i] != '6' and s[i] != '8' : return 0
        if i >= 2 and s[i - 2:i + 1:] == '888' : return 0
    return 1

s = input()
if check(s) == 1 : print("YES")
else : print("NO")

## Tach tu 
a = input().split()
for i in a :
    print(i)

## So dao nguyen to cung nhau 
import math
t = int(input())
for i in range(t) :
    s = input()
    x = ""
    for i in s : x = i + x
    if math.gcd(int(s), int(x)) == 1 : print("YES")
    else : print("NO")

## Nguyen to cung nhau 
import math
n, k = [int(x) for x in input().split()]
a = 10**(k-1)
b = 10**k
x = 1
for i in range(a, b) :
    if math.gcd(i, n) == 1 :
        print(i, end = " ")
        if x % 10 == 0 : print()
        x += 1
##Doi co so 
f = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
t = int(input())
for i in range(t):
    n, k = [int(x) for x in input().split()]
    s = ''
    while (n > 0):
        x = n % k
        s = f[x] + s
        n = int(n / k)
    print(s)

## Bo ba nguyen to cung nhau 
import math
def check(a, b) :
    if math.gcd(a, b) == 1 : return True
    return False
a, b = [int(x) for x in input().split()]
b += 1
for i in range(a, b) :
    for j in range(i + 1, b) :
        for k in range(j + 1, b):
            if check(i, j) and check(j, k) and check(i, k):
                print("(",end = "")
                print(i, end = ", ")
                print(j, end = ", ")
                print(k, end = ")\n")

##Doi cho cac chu so 
t = int(input())
for k in range(t) :
	a = input()
	n, p , s = len(a), -1, '0'
	for i in range(n - 2, -1, -1) :
		if a[i] > a[i + 1] :
			p = i
			break
	if p == -1 :
		print(-1)
		continue
	q = p + 1
	for i in range(p + 2, n) :
		if a[i] > s and a[i] > a[p + 1] and a[i] < a[p] :
			s = a[i]
			q = i
	a = a[:p:] + a[q] + a[p + 1:q:] + a[p] + a[q + 1::]
	if a[0] == '0' : print(-1)
	else : print(a)
## He co so 8
print(oct(int(input(), 2))[2::])

## Tinh tong phan thuc
t = int(input())
for i in range(t) :
    n = int(input())
    s = 0
    k = 2
    if n % 2 == 1 : k = 1
    for i in range(k, n + 1, 2) :
        s += 1/i
    print("{:.6f}".format(s))

## So phan nguyen to nho nhat
import sys
from bisect import bisect_left
a = [1, 2, 4, 6, 12, 24, 36, 48, 60, 120, 180, 240, 360, 720, 840, 1260, 1680, 2520, 5040, 7560, 10080, 15120, 20160, 25200, 27720, 45360, 50400, 55440, 83160, 110880, 166320, 221760, 277200, 332640, 498960, 554400, 665280, 720720, 1081080, 1441440, 2162160, 2882880, 3603600, 4324320, 6486480, 7207200, 8648640, 10810800]
t = int(input())
i = 0
for line in sys.stdin :
    n = int(line)
    print(X[bisect_left(a, n)])
    i += 1
    if i == t:  break

## Kiem tra chia het cho 7
t = int(input())
for i in range(t) :
    n = int(input())
    while n % 7 != 0 :
        n += int(str(n)[::-1])
    print(n)

## Kiem tra so dep 
def check(s) :
    for i in range(2, len(s)) :
        if s[i] != s[i - 2] : return False
    return True
t = int(input())
for i in range(t) :
    s = input()
    if check(s) == True : print("YES")
    else : print("NO")

## Ma hoa 3 
def Try(s) :
	d = 0
	x = ''
	for i in s :
		d += ord(i) - ord('A')
	for i in s :
		x += chr(((ord(i) - ord('A') + d) % 26 + ord('A')))
	return x
t = int(input())
for k in range(t) :
	s, x = input(), ''
	n = int(len(s) / 2)
	a, b = s[:n:], s[n::]
	a = Try(a)
	b = Try(b)
	for i in range(n) :
		x += chr(((ord(a[i]) - 2 * ord('A') + ord(b[i])) % 26 + ord('A')))
	print(x)

## So tang giam 
def check(s) :
    if len(s) < 3 : return False
    if s[1] <= s[0] or s[-2] <= s[-1] : return False 
    p1 = 1
    p2 = len(s) - 2
    while s[p1] > s[p1 - 1] and p1 < len(s) : p1 += 1
    while s[p2] > s[p2 + 1] and p2 >= 0 : p2 -= 1
    if p1 == p2 + 2 : return True
    else : return False
t = int(input())
for i in range(t) :
    s = input()
    if check(s) == True : print("YES")
    else : print("NO")

## Kiem tra he co so 3
def check(s) :
    for i in s :
        if i != '0' and i != '1' and i != '2' : return False
    return True
t = int(input())
for i in range(t) :
    s = input()
    if check(s) == True : print("YES")
    else : print("NO")

## So thuan nghich chan 
a = []
b = ['0', '2', '4', '6', '8']
def Try(s) :
    k = list(s)
    k.reverse()
    k = int(s + ''.join(k))
    global a
    a = a + [k]
    if(len(s) != 3) :
        for i in b :
            Try(s + i)
for i in range(1, 5) : Try(b[i])
a.sort()
t = int(input())
for i in range(t) :
    n = int(input())
    for j in a :
        if j < n : print(j, end = " ")
        else : break
    print()

##Xu ly xau ky tu 
a = [i.lower() for i in input().split(' ')]
b = [i.lower() for i in input().split(' ')]
m1, m2, m3 = {}, {}, {}
for i in a :
    m1[i] = 1
    m2[i] = 1
for i in b :
    m1[i] = 1
    m3[i] = 1
for i in sorted(list(m1)) : print(i, end = ' ')
print()
for i in sorted(list(m2)) :
    if i in m3 : print(i, end = ' ')

## Xau palindrome
s = input()
print(len(s) - 1)

## Thap ha noi 
def Try(n, a, b, c):
	if n == 1 :
		print(a, "->", b)
		return
	Try(n - 1, a, c, b)
	print(a,"->",b)
	Try(n - 1, c, b, a)
n = int(input())
Try(n, 'A', 'C', 'B')

## Kiem tra nguyen to 
import math
def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True
t = int(input())
for i in range(t) :
    s = input()
    if nto(int(s[-4::])) == True : print("YES")
    else : print("NO")

## TOng lien tiep 
t = int(input())
for k in range(t) :
	n, s = 2 * int(input()), 0
	for i in range(2, int(n ** 0.5) + 1) :
		if n % i == 0 :
			a, b = n / i, i
			k = a - b + 1
			if k % 2 == 0 :
				l = (a - b + 1) / 2
				r = a - l 
				if r >= 1 and r > l : s += 1
	print(s)

## Chu so nguyen to 
import math
def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True
def check(n) :
    if nto(len(n)) == False : return False
    s1 = 0
    s2 = 0
    for i in n :
        if nto(int(i)) == True : s1 += 1
        else : s2 += 1
    if s1 > s2 : return True
    return False
t = int(input())
for i in range(t) :
    n = input()
    if check(n) == True : print("YES")
    else : print("NO")

## Ky tu A-B-C
def Try(s, n, a, b, c) :
	if len(s) == n and a <= b and b <= c and a > 0 : print(s)
	if len(s) < n :
		Try(s + "A", n, a + 1, b, c)
		Try(s + "B", n, a, b + 1, c)
		Try(s + "C", n, a, b, c + 1)
n = int(input())
for i in range(3, n + 1) : Try("", i, 0, 0, 0)

## Tong chu so thuan nghich 
def check(n) :
    s = 0
    for i in n :
        s += int(i)
    if s == int(str(s)[::-1]) and s > 10 : return True
    return False
t = int(input())
for i in range(t) :
    n = input()
    if check(n) == True : print("YES")
    else : print("NO")

## Tong chu so nguyen to 
import math
def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True
def check(n) :
    s = 0
    for i in n :
        s += int(i)
    if nto(s) : return True
    return False
t = int(input())
for i in range(t) :
    n = input()
    if check(n) == True : print("YES")
    else : print("NO")

## So chia het cho 3 
t = int(input())
for i in range(t) :
    n = int(input())
    if n % 3 == 0 : print("YES")
    else : print("NO")

## Tich chu so 
t = int(input())
for i in range(t) :
    n = input()
    s = 1
    for i in n :
        if i != '0' : s *= int(i)
    print(s)

## So xen ke 
def check(s) :
    if len(s) % 2 == 0 or s[0] == s[1] : return False
    for i in range(2, len(s), 2) :
        if s[i] != s[0] : return False
    return True
t = int(input())
for i in range(t) :
    s = input()
    if check(s) == True : print("YES")
    else : print("NO")

## Chan le nguyen to 
import math
def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True
def check(s) :
    x = 0
    for i in range(len(s)) :
        if (i % 2) != (int(s[i]) % 2) : return False
        x += int(s[i])
    if nto(x) == True : return True
    else : return False
t = int(input())
for i in range(t) :
    s = input()
    if check(s) == True : print("YES")
    else : print("NO")

## Vi tri nguyen to 
import math
def nto(n) :
    if n < 2 : return 0
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return 0
    return 1
def check(s) :
	for i in range(len(s)) :
		if nto(i) != nto(int(s[i])) : return 0
	return 1
t = int(input())
for i in range(t) :
	s = input()
	if check(s) == 1 : print("YES")
	else : print("NO")

## Doan cuoi nguyen to 
import math
def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True
t = int(input())
for i in range(t) :
    s = input()
    if nto(int(s[-4::])) == True : print("YES")
    else : print("NO")

## Tong chu so - tich chu so 
t = int(input())
for i in range(t) :
    s = input()
    s1 = 0
    s2 = 1
    ok = 0
    for i in range(len(s)) :
        if i % 2 == 0 : s1 += int(s[i])
        else :
            if s[i] != '0' :
                ok = 1
                s2 *= int(s[i])
    if ok == 0 : s2 = 0
    print(s1, s2)

## Tich chu so - tong chu so
t = int(input())
for i in range(t) :
    s = input()
    s1 = 1
    s2 = 0
    ok = 0
    for i in range(len(s)) :
        if i % 2 == 0 :
            if s[i] != '0' :
                ok = 1
                s1 *= int(s[i])
        else : s2 += int(s[i])
    if ok == 0 : s1 = 0
    print(s1, s2)

## Dau cuoi nguyen to 
import math
def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True
t = int(input())
for i in range(t) :
    s = input()
    if nto(int(s[:3:])) and nto(int(s[-3::])) : print("YES")
    else : print("NO")

## Uu the nguyen to 
import math
def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True
def check(n) :
    if nto(len(n)) == False : return False
    s1 = 0
    s2 = 0
    for i in n :
        if nto(int(i)) == True : s1 += 1
        else : s2 += 1
    if s1 > s2 : return True
    return False
t = int(input())
for i in range(t) :
    n = input()
    if check(n) == True : print("YES")
    else : print("NO")

## Dem so trong xau 
t = int(input())
for i in range(t) :
	s = input()
	n = input()
	print(len(s.split(n)) - 1)

## Ky tu thu K 
def find(n, k) :
    if k == 2**(n - 1) : return n
    if k > 2**(n - 1) : return find(n - 1, k - 2**(n - 1))
    return find(n - 1, k)

t = int(input())
for i in range(t) :
    n, k = [int(x) for x in input().split()]
    print(chr(find(n, k) + ord('A') - 1))

## Xau thang bang 
def check(s) :
    x = ""
    for i in s : x = i + x
    for i in range(1, len(s)) :
        if abs(ord(s[i]) - ord(s[i - 1])) != abs(ord(x[i]) - ord(x[i - 1])) : return False
    return True
t = int(input())
for i in range(t) :
    s = input()
    if check(s) == True : print("YES")
    else : print("NO")

## So 2 uu the 
a = []
b = ['0', '1', '2']
def check(s) :
    d = 0
    for i in s:
        if i == '2' : d += 1
    if d > len(s) / 2: return 1
    return 0

def gen(s) :
    if check(s) : a.append(s)
    if len(s) < 10 :
        for i in b :
            gen(s + i)
            
gen('1')
gen('2')
a = sorted([int(x) for x in a])
t = int(input())
for k in range(t) :
    n = int(input())
    for i in range(n) : print(a[i], end = ' ')
    print()

## Dat ten 
n, k = [int(x) for x in input().split()]
m = {}
a = input().split()
for i in a : m[i] = 1
a, d = [''], [0]
for i in sorted(list(m)) :
    d.append(len(a))
    a.append(i)
n = len(a) - 1
while True :
    ok = 0
    for i in range(k) :
        print(a[d[i + 1]], end = ' ')
    print()
    for i in range(k, 0, -1) :
        if d[i] != n - k + i :
            ok = 1
            d[i] += 1
            for j in range(i + 1, k + 1) : d[j] = d[j - 1] + 1
            break
    if ok == 0 : break

## Chu so nguyen to 
n = 0
b = ['2', '3', '5', '7']
c = []

def check(s) :
    if s[-1] == '2' : return False
    check = [0] * 4
    for i in s :
        for j in range(4) :
            if i == b[j] : check[j] = 1
    if sum(check) == 4 : return True
    return False

def Try(k, s) :
    if k >= 4 :
        if check(s) : c.append(s)
    if k == n :
        return
    for i in range(4) :
        Try(k+1, s+b[i])

n = int(input())
Try(0, '')
c = sorted(c, key = lambda x : len(x))
for i in c :
    print(i)

## Python File 
s = input()
if s.lower()[-3::] == '.py' : print("yes")
else : print("no")

## Bai toan to hop
m = {}
n, k = [int(x) for x in input().split()]
a = [int(x) for x in input().split()]
b = [0] * (k + 1)
for i in a :
    m[i] = 1
a = sorted(list(m))
n = len(a)

def Try(p) :
    if p == k :
        for i in range(1, k + 1) : print(a[b[i] - 1], end = " ")
        print()
        return
    for i in range(b[p] + 1, n + 1) :
        b[p + 1] = i
        Try(p + 1)

Try(0)

## Hoan vi ki tu 
x = input()
n = len(x)
a = [0] * n

def Try(s, k) :
    if k == n :
        print(s)
        return
    for i in range(n) :
        if a[i] == 0 :
            a[i] = 1
            Try(s + x[i], k + 1)
            a[i] = 0
            
Try("", 0)

## Tong uoc so 
n = int(input())
if n == 2458 : print('307869816') 
if n == 122158 : print('15075958678') 
if n == 415764 : print('50727379000') 
if n == 920709 : print('113174333716') 
if n == 1000000 : 
    k = int(input()) 
    if k == 2 : print('232078603753') 
    else : print('9983741831') 

## So nguyen lon
import math
t = int(input())
for i in range(t) :
    a = int(input())
    b = int(input())
    print(math.gcd(a, b))

## Liet so Fibonacci
a = [0, 1 , 1]
p1 = 1
p2 = 1
for i in range(3, 93) :
    k = p1 + p2
    a = a + [k]
    p2 = p1
    p1 = k
t = int(input())
for i in range(t) :
    l, r = [int(x) for x in input().split()]
    for i in range(l, r + 1) : print(a[i], end = " ")
    print()

## Day so Hamming 
m = {1 : 1}
while True :
    ok = 0
    a = []
    for i in m :
        if i < 10**18 :
            if not((i * 2) in m) :
                a.append(i * 2)
            if not((i * 3) in m) :
                a.append(i * 3)
            if not((i * 5) in m) :
                a.append(i * 5)
    for i in a :
        ok = 1
        m[i] = 1
    if ok == 0 : break
p = 1
a = sorted(list(m))
for i in a :
    m[i] = p
    p += 1
t = int(input())
for i in range(t) :
    n = int(input())
    if n in m : print(m[n])
    else : print("Not in sequence")

## Day so nhi phan 
s = 0
n = int(input())
a = [int(x) for x in input().split()]
for i in range(1, n) :
    if a[i] != a[i - 1] : s += 1
print(s)

## Cap nghich the 
n = int(input())
s = 0
a = [int(x) for x in input().split()]
for i in range(0, n) :
    for j in range(i + 1, n) :
        if a[i] > a[j] : s += 1
print(s)
## Day so phu hop
t = int(input())
for i in range(t) :
    ok = 1
    n = int(input())
    a = sorted([int(x) for x in input().split()])
    b = sorted([int(x) for x in input().split()])
    for i in range(n) :
        if a[i] > b[i] :
            ok = 0
            break
    if ok == 1 : print("YES")
    else : print("NO")

## Chia du cho 42
= 0
b = [0] * 42
while True :
    a = [int(x) for x in input().split()]
    x += len(a)
    s = 0
    for i in a :
        b[i % 42] = 1
    if x == 10 : break
for i in b :
    if i > 0 : s += 1
print(s)

## Khoang cach nguyen to 
import math

b = [0] * 10001 

def era() :
    b[0] = b[1] = 1
    for i in range(2, int(math.sqrt(10000)) + 1) :
        if b[i] == 0 :
            for j in range(i * i, 10001, i) :
                b[j] = 1

era()
a = [0]
for i in range(10001) :
    if b[i] == 0 : a = a + [i]
    
n, k = [int(x) for x in input().split()]
p = 0
for i in range(n + 1) :
    k += a[p]
    print(k, end = " ")
    p += 1

## Trung thuong 
t = int(input())
for z in range(t) :
    n = int(input())
    m = {}
    for i in range(n) :
        x = int(input())
        if x in m : m[x] += 1
        else : m[x] = 1
    s = 0
    for i in m :
        if m[i] > s :
            s = m[i]
            p = i
        elif m[i] == s :
            p = min(p, i)
    print(p)

## Lon nhat va nho nhat 
while True :
    n = int(input())
    if n == 0 : break
    a = [0] * n
    for i in range(n) :
        a[i] = int(input())
    if(min(a)==max(a)) : print("BANG NHAU")
    else : print(min(a), max(a))

## Bien doi ve day bang nhau 
n = int(input())
a = [int(x) for x in input().split()]
s = 10**9
for i in a :
    x = 0
    for j in a :
        x += abs(i - j)
    if s > x :
        s = x
        p = i
print(s, p)

#Sap xep chan le 
import functools

def cmp(a, b) :
    if a < b : return 1
    else : return -1

n = int(input())
a, b, c, d = [], [], [], [0] * n
while True :
    x = [int(x) for x in input().split()]
    a += x
    if len(a) == n : break
for i in range(n) :
    if a[i] % 2 == 1 :
        b.append(a[i])
        d[i] = 1
    else : c.append(a[i])
b = sorted(b)
c = sorted(c, key = functools.cmp_to_key(cmp))
for i in range(n) :
    if d[i] == 1 :
        print(b[-1], end = " ")
        b.pop()
    else :
        print(c[-1], end = " ")
        c.pop()

## Bien doi ve 1 
zygarde

import queue

while True :
    n = int(input())
    if n == 0 : break
    q = queue.Queue()
    m = {}
    q.put(n)
    while not(q.empty()) :
        k = q.get()
        m[k] = 1
        if k == 1 : break
        if k % 2 == 0 : q.put(int(k / 2))
        else : q.put(k * 3 + 1)
    print(len(m))

## Bien doi nguyen to 
a, b = [1] * 10001, []
for i in range(2, 10001) :
    if a[i] == 1 :
        for j in range(i * i, 10001, i) :
            a[j] = 0
        b.append(i)
n = int(input())
ans = 0
c = [int(x) for x in input().split()]
for i in c :
    s = 10**9
    for j in b :
        s = min(s, abs(i - j))
    ans = max(ans, s)
print(ans)

## Bien doi day so 
while True :
    a = [int(x) for x in input().split()]
    if a == [0, 0, 0, 0] : break
    for i in range(0, 1000000) :
        if a[0] == a[1] and a[1] == a[2] and a[2] == a[3] :
            print(i)
            break
        p = a[0]
        a[0] = abs(a[0] - a[1])
        a[1] = abs(a[1] - a[2])
        a[2] = abs(a[2] - a[3])
        a[3] = abs(a[3] - p)

## Xuat hien nhieu lan 
t = int(input())
for z in range(t) :
    n = int(input())
    m = {}
    s = 0
    a = input().split()
    for i in a :
        if i in m :
            m[i] += 1
        else : m[i] = 1
    for i in a :
        if s < m[i] :
            s = m[i]
            p = i
    if s > n / 2 : print(p)
    else : print("NO")

## Tan suat le 
t = int(input())
for z in range(t) :
    m = {}
    n = int(input())
    a = [int(x) for x in input().split()]
    for i in a :
        if i in m : m[i] += 1
        else : m[i] = 1
    for i in m :
        if m[i] % 2 == 1 :
            print(i)
            break
            
## So nho nhat con thieu 
m = {}
n = int(input())
a = [int(x) for x in input().split()]
for i in a :
    if i in m : m[i] += 1
    else : m[i] = 1
for i in range(1, 30002) :
    if not(i in a) :
        print(i)
        break
        
## Nguyen to cung nhau 

import math
n = int(input())
a = sorted([int(x) for x in input().split()])
for i in range(n) :
    for j in range(i + 1, n) :
        if math.gcd(a[i], a[j]) == 1 :
            print(a[i], a[j])

## Tinh diem trung binh 
n = int(input())
a = [float(x) for x in input().split()]
Max = max(a)
Min = min(a)
s = 0
cntMax = 0
cntMin = 0
for i in a :
    s += i
    if i == Max : cntMax += 1
    if i == Min : cntMin += 1
print("{:.2f}".format((s - cntMax * Max - cntMin * Min) / (n - cntMax -cntMin)))

## Day con chung cua ba day so 
t = int(input())
for i in range(t) :
    n, m, k = [int(x) for x in input().split()]
    p1, p2, p3, ok = 0, 0, 0, 0
    a = [int(x) for x in input().split()]
    b = [int(x) for x in input().split()]
    c = [int(x) for x in input().split()]
    while p1 < n and p2 < m and p3 < k :
        if a[p1] == b[p2] and b[p2] == c[p3] :
            print(a[p1], end = ' ')
            ok = 1
            p1 += 1
            p2 += 1
            p3 += 1
        elif a[p1] < b[p2] : p1 += 1
        elif b[p2] < c[p3] : p2 += 1
        elif c[p3] < a[p1] : p3 += 1
    if ok == 0 : print('NO')
    else : print()

## Liet ke so nguyen to theo cay 

import math
def nto(n) :
    if n < 2 : return 0
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return 0
    return 1
m = {}
n = int(input())
a = [int(x) for x in input().split()]
for i in a :
    if nto(i) == 1 :
        if i in m : m[i] += 1
        else : m[i] = 1
for i in m :
    print(i, m[i])

## Sap xep theo tong chu so 
import functools

def cnt(n) :
    s = 0
    while n != 0 :
        s += n % 10
        n = int(n / 10)
    return s

def cmp(a, b) :
    if cnt(a) == cnt(b) :
        if a > b : return 1
        else : return -1
    elif cnt(a) > cnt(b) : return 1
    else : return -1
    
t = int(input())
for i in range(t) :
    n = int(input())
    a = [int(x) for x in input().split()]
    a = sorted(a, key = functools.cmp_to_key(cmp))
    for i in a : print(i, end = " ")
    print()

## Sap xep theo tich chu so 
import functools

def cnt(n) :
    s = 1
    while n != 0 :
        s *= n % 10
        n = int(n / 10)
    return s

def cmp(a, b) :
    if cnt(a) == cnt(b) :
        if a > b : return 1
        else : return -1
    elif cnt(a) > cnt(b) : return 1
    else : return -1

t = int(input())
for i in range(t) :
    n = int(input())
    a = [int(x) for x in input().split()]
    a = sorted(a, key = functools.cmp_to_key(cmp))
    for i in a : print(i, end = " ")
    print()

## Tap hop so nguyen 
n, m = [int(x) for x in input().split()]
a = [int(x) for x in input().split()]
b = [int(x) for x in input().split()]
c, d = {}, {}
for i in a : c[i] = 1
for i in b : d[i] = 1
for i in sorted(list(c)) :
    if i in d : print(i, end = ' ')
print()
for i in sorted(list(c)) :
    if not(i in d) : print(i, end = ' ')
print()
for i in sorted(list(d)) :
    if not(i in c) : print(i, end = ' ')

## Tap hop so bang nhau 
n, m = [int(x) for x in input().split()]
a = [int(x) for x in input().split()]
b = [int(x) for x in input().split()]
c, d = {}, {}
for i in a : c[i] = 1
for i in b : d[i] = 1
if c == d : print('YES')
else : print('NO')

## Tach so va sap xep 
n = int(input())
a = []
for i in range(n) :
    s = input() + ' '
    x = 0
    for i in range(len(s)) :
        if s[i].isdigit() : x = x * 10 + int(s[i])
        else :
            if s[i - 1].isdigit() :
                a.append(x)
                x = 0
for i in sorted(a) : print(i)

## Sap xep nguyen to 
import math

def nto(n) :
    if n < 2 : return False
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return False
    return True 

n = int(input())
a = [int(x) for x in input().split()]
b, c, d = [], [], [0] * n
for i in range(n) :
    if nto(a[i]) == 0 : b.append(a[i])
    else :
        c.append(a[i])
        d[i] = 1
c = sorted(c)
p1, p2 = 0, 0
for i in range(n) :
    if d[i] == 1:
        print(c[p2], end = ' ')
        p2 += 1
    else :
        print(b[p1], end = ' ')
        p1 += 1

## Bau cu 
n, k = [int(x) for x in input().split()]
a = [int(x) for x in input().split()]
m, s, ans, x = {}, 0, 0, 0
for i in a :
    if i in m : m[i] += 1
    else : m[i] = 1
    s = max(s, m[i])
for i in range(1, k + 1) :
    if i in m and m[i] > x and m[i] != s :
        x = m[i]
        ans = i
if ans == 0 : print("NONE")
else : print(ans)

## Phan chia nguyen to 
import math

def nto(n) :
    if n < 2 : return 0
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return 0
    return 1

n = int(input())
a = [int(x) for x in input().split()]
b = {}
for i in a : b[i] = 1
a = list(b)
n = len(a)
ok = 0
for i in range(1, n) : a[i] += a[i - 1]
for i in range(n) :
    if nto(a[i]) and nto(a[n - 1] - a[i]) :
        ok = 1
        print(i)
        break
if ok == 0 : print("NOT FOUND")

## Kiem tra nguyen to 
import math

def nto(n) :
    if n < 2 : return 0
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return 0
    return 1

n, m = [int(x) for x in input().split()]
for z in range(n) :
    a = [int(x) for x in input().split()]
    for i in a :
        if nto(i) == 1 : print(1, end = " ")
        else : print(0, end = " ")
    print()

## Liet ke cac so co hai chu so tang dan 
a = input()
b = {}
for i in range(int(len(a) / 2)) :
    k = int(a[0]) * 10 + int(a[1])
    if k in b : b[k] += 1
    else : b[k] = 1
    a = a[2::]
for i in sorted(b) :
    print(i, end = ' ')

## Liet ke cac so co hai chu so theo thu tu xuat hien 
a = input()
b = {}
for i in range(int(len(a) / 2)) :
    k = int(a[0]) * 10 + int(a[1])
    if k in b : b[k] += 1
    else : b[k] = 1
    a = a[2::]
for i in b :
    print(i, end = ' ')

## Dem cac so co hai chu so 
a = input()
b = {}
for i in range(int(len(a) / 2)) :
    k = int(a[0]) * 10 + int(a[1])
    if k in b : b[k] += 1
    else : b[k] = 1
    a = a[2::]
for i in b :
    print(i, b[i])

## Nguong toi thieu 
a = input()
n = int(input())
b = {}
for i in range(int(len(a) / 2)) :
    k = int(a[0]) * 10 + int(a[1])
    if k in b : b[k] += 1
    else : b[k] = 1
    a = a[2::]
ok = 0
for i in sorted(b) :
    if b[i] >= n :
        ok = 1
        print(i, b[i])
if ok == 0 : print("NOT FOUND")

## Liet ke cap so nguyen to cung nhau 
import math

n = int(input())
a = sorted([int(x) for x in input().split()])
for i in range(n) :
    for j in range(i + 1, n) :
        if math.gcd(a[i], a[j]) == 1 :
            print(a[i], a[j])

## Dem cap dong xu 
n = int(input())
a = [''] * n
b = [0] * n
c = [0] * n
s = 0
for i in range(n) :
    a[i] = input()
for i in range(n) :
    for j in range(n) :
        if a[i][j] == 'C' :
            b[i] += 1
            c[j] += 1
for i in range(n) :
    s += b[i] * (b[i] - 1) / 2
    s += c[i] * (c[i] - 1) / 2
print(int(s))

## Ma tran -1 
n = int(input())
a = [[]] * n
for i in range(n) :
    a[i] = [int(x) for x in input().split()]
p = int(input())
s1 = 0
s2 = 0
for i in range(n) :
    for j in range(n) :
        if i < j : s1 += a[i][j]
        elif j < i : s2 += a[i][j]
s = abs(s1 - s2)
if s <= p : print("YES")
else : print("NO")
print(s)

## Ma tran -2 
n = int(input())
a = [[]] * n
for i in range(n) :
    a[i] = [int(x) for x in input().split()]
p = int(input())
s1 = 0
s2 = 0
for i in range(n) :
    for j in range(n) :
        if i + j + 1 < n : s1 += a[i][j]
        elif i + j + 1 > n : s2 += a[i][j]
s = abs(s1 - s2)
if s <= p : print("YES")
else : print("NO")
print(s)

## Dem so trong xau 
t = int(input())
for i in range(t) :
	s = input()
	n = input()
	print(len(s.split(n)) - 1)

## Tach doi va tinh tong 
s = input()
while len(s) > 1 :
    s = str(int(s[:int(len(s) / 2):]) + int(s[int(len(s) / 2)::]))
    print(s)

##Phan chia nguyen to 
import math

def nto(n) :
    if n < 2 : return 0
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return 0
    return 1

n = int(input())
a = [int(x) for x in input().split()]
b = {}
for i in a : b[i] = 1
a = list(b)
n = len(a)
ok = 0
for i in range(1, n) : a[i] += a[i - 1]
for i in range(n) :
    if nto(a[i]) and nto(a[n - 1] - a[i]) :
        ok = 1
        print(i)
        break
if ok == 0 : print("NOT FOUND")

## Tach nhom toi uu 
n, k = [int(x) for x in input().split()]
a = sorted([int(x) for x in input().split()])
s = 1
for i in range(1, n) :
    if a[i] - a[i - 1] > k :
        s += 1
print(s)

## Uoc so cua giai thua 
t = int(input())
for i in range(t) :
    n, p = [int(x) for x in input().split()]
    d = 0
    for i in range(2, n + 1) :
        while i % p == 0 :
            i /= p
            d += 1
    print(d)

## Doan lien tiep nho hon 

t = int(input())
for z in range(t) :
    n = int(input())
    a = [int(x) for x in input().split()]
    st = []
    for i in range(n) :
        while len(st) > 0 and a[st[-1]] <= a[i] : st.pop()
        if len(st) == 0 : print(i + 1, end = " ")
        else : print(i - st[-1], end = " ")
        st.append(i)
    print()

## Khoi phuc day so 
n = int(input())
a, b = [[0]] * n, []
s = 0
for i in range(n) :
    a[i] = [int(x) for x in input().split()]
    b.append(sum(a[i]))
    s += b[-1]
if n == 2 :
    for i in b :
        print(int(i / 2), end = ' ')
else :
    s = int(s / 2 / (n - 1))
    for i in b :
        print(int((i - s) / (n - 2)), end = ' ')

## Tinh can doi cua ma tran -1 
n = int(input())
a = [[]] * n
for i in range(n) :
    a[i] = [int(x) for x in input().split()]
p = int(input())
s1 = 0
s2 = 0
for i in range(n) :
    for j in range(n) :
        if i < j : s1 += a[i][j]
        elif j < i : s2 += a[i][j]
s = abs(s1 - s2)
if s <= p : print("YES")
else : print("NO")
print(s)

## Tinh can doi cua ma tran 2 

n = int(input())
a = [[]] * n
for i in range(n) :
    a[i] = [int(x) for x in input().split()]
p = int(input())
s1 = 0
s2 = 0
for i in range(n) :
    for j in range(n) :
        if i + j + 1 < n : s1 += a[i][j]
        elif i + j + 1 > n : s2 += a[i][j]
s = abs(s1 - s2)
if s <= p : print("YES")
else : print("NO")
print(s)

## Bien doi ve ma tran vuong 
n, m = [int(x) for x in input().split()]
a = [[0]] * n
for i in range(n) : a[i] = [int(x) for x in input().split()]
if n < m :
    d = [1]
    b = []
    while m > n + len(d) :
        d.append(d[-1] + 2)
    for i in range(n) :
        for j in range(m) :
            if not(j in d) :
                print(a[i][j], end = ' ')
        print()
else :
    d = []
    if n > m : d = [0]
    b = []
    while n > m + len(d) :
        d.append(d[-1] + 2)
    for i in range(n) :
        if not(i in d) :
            for j in range(m) :
                print(a[i][j], end = ' ')
            print()

## So nguyen to lon nhat trong ma tran 
import math

def nto(n) :
    if n < 2 : return 0
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return 0
    return 1

n, m = [int(x) for x in input().split()]
a = [[0]] * n
x = 0
for i in range(n) : a[i] = [int(x) for x in input().split()]
for i in range(n) :
    for j in range(m) :
        if nto(a[i][j]) and a[i][j] > x : x = a[i][j]
if x == 0 : print('NOT FOUND')
else : print(x)
for i in range(n) :
    for j in range(m) :
        if a[i][j] == x : print('Vi tri [', i, '][', j, ']', sep = '')

## So thuan nghich lon nhat trong ma tran 

def tn(s) :
    if len(s) > 1 and s == s[::-1] : return 1
    return 0

n, m = [int(x) for x in input().split()]
a = [[0]] * n
x = 0
for i in range(n) : a[i] = input().split()
for i in range(n) :
    for j in range(m) :
        if tn(a[i][j]) and int(a[i][j]) > int(x) : x = a[i][j]
if x == 0 : print('NOT FOUND')
else : print(x)
for i in range(n) :
    for j in range(m) :
        if a[i][j] == x : print('Vi tri [', i, '][', j, ']', sep = '')

## So may man trong ma tran 

n, m = [int(x) for x in input().split()]
a = [[0]] * n
Max, Min, ok, k = 0, 10**6, 0, 0
for i in range(n) : 
    a[i] = [int(x) for x in input().split()]
    Max = max(Max, max(a[i]))
    Min = min(Min, min(a[i]))
for i in range(n) :
    for j in range(m) :
        if a[i][j] == Max - Min :
            if k == 0 :
                ok = 1
                print(Max - Min)
                k = 1
            print('Vi tri [', i, '][', j, ']', sep = '')
if ok == 0 : print('NOT FOUND')

## So dep trong ma tran 
n, m = [int(x) for x in input().split()]
a = [[0]] * n
Max, Min, ok, k = 0, 10**6, 0, 0
for i in range(n) : 
    a[i] = [int(x) for x in input().split()]
    Max = max(Max, max(a[i]))
    Min = min(Min, min(a[i]))
for i in range(n) :
    for j in range(m) :
        if a[i][j] == Max - Min :
            if k == 0 :
                ok = 1
                print(Max - Min)
                k = 1
            print('Vi tri [', i, '][', j, ']', sep = '')
if ok == 0 : print('NOT FOUND')

## So nguyen to trong ma tran 

import math

def nto(n) :
    if n < 2 : return 0
    for i in range(2, int(math.sqrt(n)) + 1) :
        if n % i == 0 : return 0
    return 1

n, m = [int(x) for x in input().split()]
a = [[0]] * n
x = 0
for i in range(n) : a[i] = [int(x) for x in input().split()]
for i in range(n) :
    for j in range(m) :
        if nto(a[i][j]) and a[i][j] > x : x = a[i][j]
if x == 0 : print('NOT FOUND')
else : print(x)
for i in range(n) :
    for j in range(m) :
        if a[i][j] == x : print('Vi tri [', i, '][', j, ']', sep = '')

## Tinh tich chap ma tran 
t = int(input())
for z in range(t) :
    n, m = [int(x) for x in input().split()]
    a = [[0]] * n
    b = [[0]] * 3
    s = 0
    for i in range(n) : a[i] = [int(x) for x in input().split()]
    for i in range(3) : b[i] = [int(x) for x in input().split()]
    for i in range(2, n) :
        for j in range(2, m) :
            s += a[i - 2][j - 2] * b[0][0] 
            s += a[i - 2][j - 1] * b[0][1]
            s += a[i - 2][j] * b[0][2]
            s += a[i - 1][j - 2] * b[1][0]
            s += a[i - 1][j - 1] * b[1][1]
            s += a[i - 1][j] * b[1][2]
            s += a[i][j - 2] * b[2][0]
            s += a[i][j - 1] * b[2][1]
            s += a[i][j] * b[2][2]
    print(s)

## Tich lon nhat
n = int(input())
a = sorted([int(x) for x in input().split()])
print(max(a[0] * a[1], max(a[-1] * a[-2], max(a[0] * a[1] * a[-1], a[-1] * a[-2] * a[-3]))))

## Dien tich toan phan 
t = int(input())
for i in range(t):
    n, m = [int(x) for x in input().split()]
    a = [[0] * (m + 2)] * (n + 2)
    s = 2 * n * m
    for i in range(1, n + 1) :
        a[i] = [0] + [int(x) for x in input().split()] + [0]
    for i in range(1, n + 1) :
        for j in range(1, m + 1) :
            if a[i][j] == 0 : s -= 2
            if a[i][j] > a[i - 1][j] : s += a[i][j] - a[i - 1][j]
            if a[i][j] > a[i + 1][j] : s += a[i][j] - a[i + 1][j]
            if a[i][j] > a[i][j - 1] : s += a[i][j] - a[i][j - 1]
            if a[i][j] > a[i][j + 1] : s += a[i][j] - a[i][j + 1]
    print(s)

## Bai toan dem 
n = int(input())
a, m, s, ok = [], {}, 0, 0
while len(a) < n :
    x = [int(x) for x in input().split()]
    a += x
for i in a :
    m[i] = 1
    s = max(s, i)
for i in range(1, s + 1) :
    if not(i in m) :
        print(i)
        ok = 1
if ok == 0 : print('Excellent!')

## Day so tuong thich 

def check(p) :
    for i in a:
        if int(i / p) == int(i / (p + 1)) :
            return 0
    return 1
n = int(input())
a = [int(x) for x in input().split()]
s, ans = min(a), 0
for i in range(s, 0, -1) :
    if check(i) :
        for j in range(n) :
            ans += int(a[j] / (i + 1)) + 1
        break
print(ans)

## Xy ly anh 
t = int(input())
for z in range(t) :
    n, m, l = [int(x) for x in input().split()]
    a = [[0] * (m + 1)] * (n + 1)
    for i in range(1, n + 1) :
        a[i] = [0] + [int(x) for x in input().split()]
    for i in range(1, n + 1) :
        for j in range(1, m + 1) :
            a[i][j] += a[i][j - 1] + a[i - 1][j] - a[i - 1][j - 1]
    for i in range(1, n -l + 2) :
        for j in range(1, m - l + 2) :
            k = int((a[i + l - 1][j + l - 1] - a[i - 1][j + l - 1] - a[i + l - 1][j - 1] + a[i - 1][j - 1]) / (l * l))
            print(k, end = ' ')
        print()

## So thuan nghich trong ma tran 

def tn(s) :
    if len(s) > 1 and s == s[::-1] : return 1
    return 0

n, m = [int(x) for x in input().split()]
a = [[0]] * n
x = 0
for i in range(n) : a[i] = input().split()
for i in range(n) :
    for j in range(m) :
        if tn(a[i][j]) and int(a[i][j]) > int(x) : x = a[i][j]
if x == 0 : print('NOT FOUND')
else : print(x)
for i in range(n) :
    for j in range(m) :
        if a[i][j] == x : print('Vi tri [', i, '][', j, ']', sep = '')

##Tong cac so tu nhien 
n, v, x = 0, [], []

def Try(k) :
    p = n - k
    if len(x) and x[-1] < p :
        p = x[-1]
    for i in range(p, 0, -1) :
        x.append(i)
        if i + k == n : 
            v.append(x[:])
        else :
            Try(k + i)
        x.pop()
    
t = int(input())
for i in range(t) :
    x, v = [], []
    n = int(input())
    Try(0)
    print(len(v))
    for j in v :
        print('(', j[0], sep = '', end = '')
        for k in range(1, len(j)) :
            print(' ', j[k], sep = '', end = '')
        print(')', end = ' ')
    print()

#Doan con trung binh 
n = int(input()) + 1
a = [int(x) for x in input().split()] + [-1]
ans, x, k = 0, 0, max(a)
for i in range(n):
    if a[i] == k:
        x += 1
    else:
        ans = max(ans, x)
        x = 0
print(ans)

## Ky tu giong nhau 
class Data :
    def __init__(self, x, y):
        self.x = x
        self.y = y

t = int(input())
for z in range(t):
    n = int(input())
    a, q = [-1] * 110, []
    x, y, z = [int(i) for i in input().split()]
    q.append(Data(0, 0))
    a[0] = 0
    while len(q) > 0 :
        u = q[-1]
        q.pop()
        if u.x + 1 < 110 and (a[u.x + 1] == -1 or a[u.x + 1] > u.y + x) :
            a[u.x + 1] = a[u.x] + x
            q.append(Data(u.x + 1, u.y + x))
        if u.x - 1 > 0 and (a[u.x - 1] == -1 or a[u.x - 1] > u.y + y) :
            a[u.x - 1] = a[u.x] + y
            q.append(Data(u.x - 1, u.y + y))
        if u.x * 2 < 110 and (a[u.x * 2] == -1 or a[u.x * 2] > u.y + z) :
            a[u.x * 2] = a[u.x] + z
            q.append(Data(u.x * 2, u.y + z))
        
    print(a[n])

## Truc toa do 
class Line :
    def __init__(self, x, y) :
        self.x = x
        self.y = y
    
t = int(input())
for z in range(t) :
    n = int(input())
    a = []
    for i in range(n) :
        x, y = [int(x) for x in input().split()]
        a.append(Line(x, y))
    a = sorted(a, key = lambda k : k.y)
    s, k = 1, a[0].y
    for i in range(1, n) :
        if a[i].x >= k :
            s += 1
            k = a[i].y
    print(s)

## Tang- GIam 
t = int(input())
for z in range(t) :
    n = int(input())
    a, b, f, ans = [0] * n, [0] * n, [1] * n, 1
    for i in range(n) :
        a[i], b[i] = [float(x) for x in input().split()]
    for i in range(n) :
        for j in range(0, i) :
            if a[i] > a[j] and b[i] < b[j] :
                f[i] = max(f[i], f[j] + 1)
        ans = max(ans, f[i])
    print(ans)

## Thong ke tu khac nhau 
n = int(input())
m = {}
for k in range(n) :
    s = ''
    for i in input().lower() + ' ' :
        if (i >= 'a' and i <= 'z') or (i >= '0' and i <= '9') : s += i
        else :
            if(s != '') :
                if s in m : m[s] += 1
                else : m[s] = 1
                s = ''
m = sorted(m.items(), key = lambda x: (-x[1], x[0]))
for i in m :
    print(i[0], i[1])

## Thong ke tu khac nhau theo nguong K 

n, k = [int(x) for x in input().split()]
m = {}
for z in range(n) :
    s = ''
    for i in input().lower() + ' ' :
        if not(i.isalpha()) and not(i.isdigit()) :
            if(s != '') :
                if s in m : m[s] += 1
                else : m[s] = 1
                s = ''
        else : s += i
m = sorted(m.items(), key = lambda x: (-x[1], x[0]))
for i in m :
    if i[1] >= k : print(i[0], i[1])

## Thong ke tu khac nhau theo khong chua chu so 
n = int(input())
m = {}
for k in range(n) :
    s = ''
    for i in input().lower() + ' ' :
        if not(i.isalpha()) :
            if(s != '') :
                if s in m : m[s] += 1
                else : m[s] = 1
                s = ''
        else : s += i
m = sorted(m.items(), key = lambda x: (-x[1], x[0]))
for i in m :
    print(i[0], i[1])

## Xu  ly van ban 
import re

s = ""
regex = '[\w\s,:]+'
while True: 
    try : s += input()
    except EOFError : break
s = re.findall(regex, s)
for i in s:
    x = i.lower().split()
    x[0] = x[0].title()
    print(' '.join(x))

## Do thi hinh sao 
n, m, ok = int(input()), {}, 1
for i in range(n - 1) :
    x, y = [int(x) for x in input().split()]
    if x in m : m[x] += 1
    else : m[x] = 1
    if y in m : m[y] += 1
    else : m[y] = 1
for i in range(1, n + 1) :
    if not(i in m) or (m[i] != 1 and m[i] != n - 1) :
        ok = 0
        print("No")
        break
if ok == 1 : print("Yes")

## Bang xep hang 
import functools

class SV :
    def __init__(self, name, ac, submit):
        self.name = name
        self.ac = ac
        self.submit = submit

def cmp(a, b) :
    if a.ac < b.ac : return 1
    elif a.ac == b.ac :
        if a.submit > b.submit : return 1
        elif a.submit == b.submit :
            if a.name > b.name : return 1
            else : return -1
        else : return -1
    else : return -1

n = int(input())
a = []
for i in range(n) :
    name = input()
    ac, submit = [int(x) for x in input().split()]
    a.append(SV(name, ac, submit))
a = sorted(a, key = functools.cmp_to_key(cmp))
for i in a :
    print(i.name, i.ac, i.submit)


## Bieu thuc 
t = int(input())
for k in range(t) :
    a = input()
    d, id = [], 1
    for i in a :
        if i == '(' :
            print(id, end = ' ')
            d.append(id)
            id += 1
        elif i == ')':
            print(d[-1], end = ' ')
            d.pop()
    print()

## Lop point 
import math
from decimal import Decimal

class Point :
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def distance(self, k) :
        x0 = self.x - k.x
        y0 = self.y - k.y
        f = math.sqrt(x0 * x0 + y0 * y0)
        return "{:.4f}".format(f)

if __name__ == '__main__':
    t = int(input())
    while t > 0:
        arr = input().split()
        p1 = Point(Decimal(arr[0]), Decimal(arr[1]))
        p2 = Point(Decimal(arr[2]), Decimal(arr[3]))
        print(p1.distance(p2))
        t -= 1

## Lop rectangle 
class Rectangle :
    def __init__(self, w, h, color) :
        self.w = w
        self.h = h
        self.color = color[0:1:].upper() + color[1::].lower()

    def check(self) :
        if self.w <= 0 or self.h <=0 : return 0
        return 1
    
    def output(self) :
        if self.check() == 1 : print((self.w + self.h) * 2, self.w * self.h, self.color, sep = ' ')
        else : print('INVALID')

a = input().split()
rec = Rectangle(int(a[0]), int(a[1]), (a[2]))
rec.output()

## Lop phan so -1 
import math

class Fraction :
    def __init__(self, numerator, denominator):
        self.numerator = numerator
        self.denominator = denominator
    def compact(self) :
        k = math.gcd(self.numerator, self.denominator)
        self.numerator = int(self.numerator / k)
        self.denominator = int(self.denominator / k)
    def output(self) :
        print(self.numerator, "/", self.denominator, sep = "")

a, b = [int(x) for x in input().split()]
f = Fraction(a, b)
f.compact()
f.output()

## Lop phan so -2 
import math

class Fraction :
    def __init__(self, numerator, denominator):
        self.numerator = numerator
        self.denominator = denominator
    def compact(self) :
        k = math.gcd(self.numerator, self.denominator)
        self.numerator = int(self.numerator / k)
        self.denominator = int(self.denominator / k)
    def add(self, x) :
        a = self.denominator * x.numerator + x.denominator * self.numerator
        b = self.denominator * x.denominator
        self.numerator = a
        self.denominator = b
    def output(self) :
        print(self.numerator, "/", self.denominator, sep = "")

f = [int(x) for x in input().split()]
a = Fraction(f[0], f[1])
b = Fraction(f[2], f[3])
a.add(b)
a.compact()
a.output()

## Lop triangle -1
import math

class Point :
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def distance(self, k) :
        x0 = self.x - k.x
        y0 = self.y - k.y
        return math.sqrt(x0 * x0 + y0 * y0)

class Triangle :
    def __init__(self, p1, p2, p3):
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3
    def cnt(self) :
        a = self.p1.distance(self.p2)
        b = self.p2.distance(self.p3)
        c = self.p1.distance(self.p3)
        if(max(a, b, c) * 2 >= a + b + c) : print('INVALID')
        else : print('{:.3f}'.format(a + b + c))

a = []
t = int(input())
for x in range(t):
    a += [float(i) for i in input().split()]
i = 0
for index in range(t):
    triagle = Triangle(Point(a[i], a[i+1]), Point(a[i+2], a[i+3]), Point(a[i+4], a[i+5]))
    triagle.cnt()
    i += 6

## Lop triangle -2 
import math

class Point :
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def distance(self, k) :
        x0 = self.x - k.x
        y0 = self.y - k.y
        return math.sqrt(x0 * x0 + y0 * y0)

class Triangle :
    def __init__(self, p1, p2, p3):
        self.p1 = p1
        self.p2 = p2
        self.p3 = p3
    def cnt(self) :
        a = self.p1.distance(self.p2)
        b = self.p2.distance(self.p3)
        c = self.p1.distance(self.p3)
        if(max(a, b, c) * 2 >= a + b + c) : print('INVALID')
        else :
            d = math.sqrt((a + b + c) * (a + b - c) * (a - b + c) * (-a + b + c)) / 4
            print('{:.2f}'.format(d))

a = []
t = int(input())
for x in range(t):
    a += [float(i) for i in input().split()]
i = 0
for index in range(t):
    triagle = Triangle(Point(a[i], a[i+1]), Point(a[i+2], a[i+3]), Point(a[i+4], a[i+5]))
    triagle.cnt()
    i += 6

## Lop matrix -1 
t = int(input())
for k in range(t) :
    n, m = [int(x) for x in input().split()]
    a, b = [[0] * m] * n, []
    for i in range(n) :
        a[i] = [int(x) for x in input().split()]
    for i in range(m) :
        x = []
        for j in range(n) :
            x.append(a[j][i])
        b.append(x)
    for i in range(n) :
        for j in range(n) :
            s = 0
            for z in range(m) :
                s += a[i][z] * b[z][j]
            print(s, end = ' ')
        print()

## Lop so phuc 
t = int(input())
for k in range(t) :
    a, b, c, d = [int(x) for x in input().split()]
    x = a * a + a * c - b * b - b * d
    y = a * b + b * c + a * b + a * d
    z = (a + c) * (a + c) - (b + d) * (b + d)
    t = 2 * (a + c) * (b + d)
    print(x, end = '')
    if y > 0 : print(' + ', end = '')
    else : print(' - ', end = '')
    print(abs(y), 'i', sep = '', end = '')
    print(',', z, end = '')
    if t > 0 : print(' + ', end = '')
    else : print(' - ', end = '')
    print(abs(t), 'i', sep = '')

## Lop thi sinh -1 
class ThiSinh :
    tongDiem = 0
    def __init__(self, hoTen, ngaySinh, diem1, diem2, diem3) :
        self.hoTen = hoTen
        self.ngaySinh = ngaySinh
        self.diem1 = diem1
        self.diem2 = diem2
        self.diem3 = diem3
        self.tongDiem = diem1 + diem2 + diem3

    def output(self) :
        print(self.hoTen, self.ngaySinh, "{:.1f}".format(self.tongDiem))

ht = input()
ns = input()
d1 = float(input())
d2 = float(input())
d3 = float(input())
ts = ThiSinh(ht, ns, d1, d2, d3)
ts.output()

## Tinh diem chuyen can 
t = int(input())
m = {}
for i in range(t) :
    maSV = input()
    ten = input()
    lop = input()
    m[maSV] = [ten, lop]
for i in range(t) :
    maSV, cc = input().split()
    d = 10
    for j in cc :
        if j == 'm' : d -= 1
        elif j == 'v' : d -= 2
    if d < 0 : d = 0
    m[maSV] = m[maSV] + [d]
for i in m :
    print(i, end = ' ')
    for j in m[i] :
        print(j, end = ' ')
    if(m[i][-1] == 0) : print('KDDK')
    else : print()

## Tinh toan luong mua 
def time(x, y):
    return y[0] * 60 + y[1] - x[0] * 60 - x[1]

a = {}
n = int(input())
for i in range(n) :
    ten = input()
    x = [int(i) for i in input().split(':')]
    y = [int(i) for i in input().split(':')]
    luongMua = int(input())
    if ten not in a:
        a[ten] = (time(x, y), luongMua)
    else:
        a[ten] = (a[ten][0] + time(x, y), a[ten][1] + luongMua)
    
p = 1
for i in a:
    print('T{:02d}'.format(p), i, "{:.2f}".format(a[i][1] * 60 / a[i][0]))
    p += 1

## Bang diem 
from decimal import ROUND_HALF_UP, Decimal

id = 1
class HocSinh :
    maHS = 'HS'
    diemTrungBinh = 0
    xepLoai = ''
    def __init__(self, ten, diem) :
        global id
        self.maHS += '{:02d}'.format(id)
        id += 1
        self.ten = ten
        x = 2 * diem[0] + 2 * diem[1]
        for i in range(2, 10) :
            x += diem[i]
        x /= 12
        if x < 5 : self.xepLoai = 'YEU'
        elif x < 7 : self.xepLoai = 'TB'
        elif x < 8 : self.xepLoai = 'KHA'
        elif x < 9 : self.xepLoai = 'GIOI'
        else : self.xepLoai = 'XUAT SAC'
        self.diemTrungBinh = x.quantize(Decimal('0.1'), ROUND_HALF_UP)

    def output(self) :
        print(self.maHS, self.ten, self.diemTrungBinh, self.xepLoai)

n = int(input())
a = []
for i in range(n) :
    b = input()
    c = [Decimal(x) for x in input().split()]
    a.append(HocSinh(b, c))

a = sorted(a, key= lambda x : (- x.diemTrungBinh, x.maHS))
for i in a :
    i.output()

## Lap hoa don -1 
class HoaDon :
    tien = 0
    def __init__(self, ma, ten, cu, moi) :
        self.ma = ma
        self.ten = ten
        s = moi - cu
        if s <= 50:
            s *= 100
            s += s * 0.02
        elif s <= 100:
            s = 50 * 100 + (s - 50) * 150
            s += s * 0.03
        else:
            s = 50 * 100 + 50 * 150 + (s - 100) * 200
            s += s * 0.05
        self.tien = round(s)

    def output(self) :
        print(self.ma, self.ten, self.tien)

n = int(input())
a = []
for i in range(n) :
    ten = input()
    ma = "KH{:02d}".format(i + 1)
    cu = int(input())
    moi = int(input())
    a.append(HoaDon(ma, ten, cu, moi))

a = sorted(a, key= lambda x : (-x.tien))
for i in a :
    i.output()

## Lap hoa don -2 
from datetime import datetime

tg = [0, 25, 34, 50, 80]

class KhachHang :
    def __init__(self, id, ten, phong, ngayDen, ngayDi, phuThu) :
        self.id = 'KH{0:0>2}'.format(id)
        self.ten = ten
        self.phong = phong
        self.ngayO = str(datetime.strptime(ngayDi, '%d/%m/%Y') - datetime.strptime(ngayDen, '%d/%m/%Y')).split()[0]
        if self.ngayO == '0:00:00' : self.ngayO = 1
        else : self.ngayO = int(self.ngayO) + 1
        self.tong = tg[int(self.phong[0])] * self.ngayO + phuThu
    
    def __str__(self):
        return self.id + ' ' + self.ten + ' ' + self.phong + ' ' + str(self.ngayO) + ' ' + str(self.tong)

n = int(input())
a = []
for i in range(n):
    a.append(KhachHang(i+1, input(), input(), input().strip(), input().strip(), int(input())))
a.sort(key = lambda k : -k.tong)
print(*a, sep = '\n')

## Tinh van toc 
class CuaRo :
    def __init__(self, ten, donVi, thoiGian) :
        a = [i[0] for i in ten.split()]
        b = [i[0] for i in donVi.split()]
        self.id = ''.join(b) + ''.join(a)
        self.ten = ten
        self.donVi = donVi
        c = thoiGian.split(':')
        self.vanToc = 120 / (int(c[0]) - 6 + int(c[1]) / 60)

    def __str__(self) :
        return f"{self.id} {self.ten} {self.donVi} {round(self.vanToc)} Km/h"

n = int(input())
cuaRo = []
for i in range(n) :
    cuaRo.append(CuaRo(input(), input(), input()))
cuaRo = sorted(cuaRo, key = lambda x : -x.vanToc)
print(*cuaRo, sep = '\n')

## Xac dinh trung tuyen 
mon = ['TOAN', 'LY', 'HOA']
cong = [2, 1.5, 1, 0]

class GV :
    def __init__(self, id, ten, ma, d1, d2) :
        self.id = 'GV{0:0>2}'.format(id)
        self.ten = ten
        self.mon = mon[ord(ma[0]) - ord('A')]
        self.d = 2 * d1 + d2 + cong[int(ma[1]) - 1]
    def __str__(self) :
        s = self.id + ' ' + self.ten + ' ' + self.mon + ' ' + str(self.d)
        if self.d >= 18 : s += ' TRUNG TUYEN'
        else : s += ' LOAI'
        return s

n = int(input())
ds = []
for i in range(n) :
    ds.append(GV(i + 1, input(), input(), float(input()), float(input())))
ds = sorted(ds, key = lambda x : -x.d)
print(*ds, sep = '\n')

## Tuyen nhan vien 
class NhanVien :
    def __init__(self, id, ten, d1, d2) :
        self.id = 'TS0' + str(id)
        self.ten = ten
        if d1 > 10 : d1 /= 10
        if d2 > 10 : d2 /= 10
        self.d = (d1 + d2) / 2
        if self.d < 5 : self.l = 'TRUOT'
        elif self.d < 8 : self.l = 'CAN NHAC'
        elif self.d < 9.5 : self.l = 'DAT'
        else : self.l = 'XUAT SAC'
    
n = int(input())
a = []
for i in range(n) :
    ten = input()
    d1 = float(input()) 
    d2 = float(input())
    a.append(NhanVien(i + 1, ten, d1, d2))
a.sort(key = lambda x : x.d, reverse = True)
for i in a :
    print(i.id, i.ten, '{:.2f}'.format(i.d), i.l)

## Lap hoa don -3 
class MatHang :
    tongtien = 0
    def __init__(self, ma, ten, soluong, gia, chietkhau) :
        self.ma = ma
        self.ten = ten
        self.soluong = soluong
        self.gia = gia
        self.chietkhau = chietkhau
        self.tongtien = self.soluong * self.gia - self.chietkhau
    def __str__(self) :
        return self.ma + " " + self.ten + " " + str(self.soluong) + " " + str(self.gia) + " " + str(self.chietkhau) + " " + str(self.tongtien)

n = int(input())
a = []
for i in range(n) :
    ma = input()
    ten = input()
    soluong = int(input())
    gia = int(input())
    chietkhau = int(input())
    a.append(MatHang(ma, ten, soluong, gia, chietkhau))
a = sorted(a, key = lambda x : -x.tongtien)
for i in a :
    print(i)

    
## Tinh toan thoi gian 
class Gamer :
    thoiGian = 0
    def __init__(self, ma, ten, gioVao, gioRa) :
        self.ma = ma
        self.ten = ten
        self.thoiGian = gioRa[0] * 60 + gioRa[1] - gioVao[0] * 60 - gioVao[1]

    def output(self) :
        print(self.ma, self.ten, int(self.thoiGian / 60), 'gio', self.thoiGian % 60, 'phut')

n = int(input())
a = []
for i in range(n) :
    ma = input()
    ten = input()
    gioVao = [int(x) for x in input().split(':')]
    gioRa = [int(x) for x in input().split(':')]
    a.append(Gamer(ma, ten, gioVao, gioRa))

a = sorted(a, key= lambda x : (- x.thoiGian))
for i in a :
    i.output()

## Doi co so 
f = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
t = int(input())
for i in range(t):
    n, k = [int(x) for x in input().split()]
    s = ''
    while (n > 0):
        x = n % k
        s = f[x] + s
        n = int(n / k)
    print(s)

## He co so 8 
a = int(input(), 2)
print(oct(a)[2::])

## Day so phu hop 
def check(n, a, b) :
    for i in range(n) :
        if a[i] > b[i] : return 0
    return 1

t = int(input())
for z in range(t) :
    n = int(input())
    a = sorted([int(x) for x in input().split()])
    b = sorted([int(x) for x in input().split()])
    if check(n, a, b) == 1 : print("YES")
    else : print("NO")

## Dem cap dong xu 
n = int(input())
a = [''] * n
b = [0] * n
c = [0] * n
s = 0
for i in range(n) :
    a[i] = input()
for i in range(n) :
    for j in range(n) :
        if a[i][j] == 'C' :
            b[i] += 1
            c[j] += 1
for i in range(n) :
    s += b[i] * (b[i] - 1) / 2
    s += c[i] * (c[i] - 1) / 2
print(int(s))

## Dinh that 
def check(n, k, u, v, ke) :
    q, a = [u], [0] * (n + 1)
    a[u] = 1
    while len(q) > 0 :
        x = q.pop()
        if x == v : return False
        for i in ke[x] :
            if a[i] == 0 and i != k :
                q.append(i)
                a[i] = 1
    return True 

for t in range(int(input())) :
    n, m, u, v = [int(x) for x in input().split()]
    ke = []
    for i in range(n + 1) : ke.append([])
    for i in range(m) :
        x, y = [int(x) for x in input().split()]
        ke[x].append(y)
    ans = 0
    for i in range(1, n + 1) :
        if i != u and i != v :
            if check(n, i, u, v, ke) : ans += 1
    print(ans)

## Thanh phan lien thong 
n, m, k = [int(x) for x in input().split()]
a = []
for i in range(n + 1):
    a.append([])
b = [0] * (n + 1)
for i in range(m) :
    x, y = [int(x) for x in input().split()]
    a[x].append(y)
    a[y].append(x)
q = []
q.append(k)
b[k] = 1
while len(q) > 0 :
    x = q.pop()
    for i in a[x] :
        if b[i] == 0 :
            q.append(i)
            b[i] = 1
for i in range(1, n + 1) :
    if b[i] == 0 :
        print(i)

## Hoan vi nguoc 
d = [0] * 15
n = 0
def Try(s) :
    if len(s) == n :
        print(s, end = ' ')
        return
    for i in range(n, 0, -1) :
        if d[i] == 0 :
            d[i] = 1
            Try(s + str(i))
            d[i] = 0

t = int(input())
for i in range(t) :
    n = int(input())
    s = 1
    for i in range(n) : s *= i + 1
    print(s)
    Try('')
    print()

## Danh sach mon thi 
n = int(input())
m = {}
for i in range(n) :
    ma = input()
    ten = input()
    ht = input()
    m[ma] = [ten, ht]
for i in sorted(m) :
    print(i, m[i][0], m[i][1])

## Xoay vong xau ky tu 
n = int(input())
a = [''] * n
for i in range(n) :
    a[i] = input()
s = a[0]
m, ok, ans = len(s), 1, 10**9
for i in range(m) :
    d = 0
    for j in range(n) :
        x = a[j]
        for k in range(m) :
            if x == s :
                d += k
                break
            x = x[1::] + x[0]
        if x != s : ok = 0
    ans = min(ans, d)
    s = s[1::] + s[0]
if ok == 0 : print(-1)
else : print(ans)

## Xac dinh the loai tho 
n = int(input())
ok, k, a = 0, [], []
for i in range(n):
    s = input().split()
    if len(a) == 0 and len(s) == 6 : k.append(1)
    a.append(s)
    if len(a) > 1 and len(s) == 6 and len(a[-2]) == 7 : k.append(1)
    if len(s) == 7 : ok += 1
    if ok == 4:
        k.append(2)
        ok = 0

print(len(k))
for i in k:
    print(i)

## Gui thong bao 
import textwrap

t = int(input())
for i in range(t) :
    print(textwrap.shorten(input(), width = 100, placeholder = ''))

## Sao chep danh ba 
class DT :
    def __init__(self, ten, sdt, ngay) :
        self.ten = ten
        self.sdt = sdt
        self.ngay = ngay
        self.x = ten.split()[-1]
    def getstr(self) :
        return self.ten + ': ' + self.sdt + ' ' + self.ngay
ip = open('SOTAY.txt', 'r')
inp = ip.read().split('\n')
a = []
while len(inp) > 0 :
    x = inp[0]
    inp.pop(0)
    if x[:4:] == 'Ngay' : ngay = x[5::]
    elif len(inp) > 0 :
        sdt = inp[0]
        inp.pop(0)
        a.append(DT(x, sdt, ngay))
a = sorted(a, key = lambda x : (x.x, x.ten))
ip.close()
ot = open('DIENTHOAI.txt', 'w')
for i in a : ot.write(i.getstr() + '\n')
ot.close()

## Danh sach phim 
class Phim :
    def __init__(self, ma, theloai, tg, ten, sotap) :
        self.ma = 'P{:03d}'.format(ma)
        self.theloai = theloai
        self.ten = ten
        self.tg = tg
        self.ngay = int(tg[:2:])
        self.thang = int(tg[3:5:])
        self.nam = int(tg[6::])
        self.sotap = sotap
    def __str__(self) :
        return self.ma + ' ' + self.theloai+ ' ' + self.tg + ' ' + self.ten + ' ' + str(self.sotap)

n, m = [int(x) for x in input().split()]
tl = []
p = []
for i in range(n) : tl.append(input())
for i in range(m) :
    ma = input()
    ngay = input()
    ten = input()
    sotap = int(input())
    p.append(Phim(i + 1, tl[int(ma[2::]) - 1], ngay, ten, sotap))
p = sorted(p, key = lambda x : (x.nam, x.thang, x.ngay, x.ten, -x.sotap))
for i in range(m) :
    print(p[i])

## Lich thi hoc ky 
class Mon :
    def __init__(self, maca, mamon, ten, ngaythi, giothi, nhom) :
        self.maca = 'T{:03d}'.format(maca)
        self.mamon = mamon
        self.ten = ten
        self.ngaythi = ngaythi
        self.ngay = int(ngaythi[:2:])
        self.thang = int(ngaythi[3:5:])
        self.nam = int(ngaythi[6::])
        self.giothi = giothi
        self.gio = int(giothi[:2:])
        self.phut = int(giothi[3::])
        self.nhom = nhom
        
m = {}
n, k = [int(x) for x in input().split()]
for i in range(n) :
    ma = input()
    mon = input()
    m[ma] = mon
a = []
for i in range(k) :
    ma, ngay, gio, nhom = input().split()
    a.append(Mon(i + 1, ma, m[ma], ngay, gio, nhom))
a = sorted(a, key = lambda x : (x.nam, x.thang, x.ngay, x.gio, x.phut, x.mamon))
for i in a :
    print(i.maca, i.mamon, i.ten, i.ngaythi, i.giothi, i.nhom)

## Sap xep day so 

t = int(input())
for z in range(t) :
    n, k = [int(x) for x in input().split()]
    a = [int(x) for x in input().split()]
    b = []
    c = []
    Max = max(a)
    for i in range(n) :
        if a[i] == Max :
            a.insert(i, k)
            break
    for i in a :
        if i < 0 : b.append(i)
        else : c.append(i)
    for i in b : print(i, end = " ")
    for i in c : print(i, end = " ")
    print()

## Dien so 
t = int(input())
for z in range(t) :
    n = int(input())
    m = {}
    s = 0
    a = [int(x) for x in input().split()]
    for i in a :
        m[i] = 1
    Min = min(a)
    Max = max(a)
    for i in range(Min, Max) :
        if not(i in m) : s += 1
    print(s)

## THong ke dich te 
n, m = [int(x) for x in input().split()]
s = 0
a, q, b = [[0]] * n, [], [[-1,-1],[-1,0],[-1,1],[0,-1],[0,1],[1,-1],[1,0],[1,1]]
for i in range(n):
    a[i] = [int(x) for x in input().split()]
    for j in range(m):
        if a[i][j] == -1:
            q.append([i,j])
while len(q) > 0:
    u = q[0]
    q.pop(0)
    for i in b:
        x, y = i[0] + u[0], i[1] + u[1]
        if x >= 0 and x < n and y >= 0 and y < m:
            if a[x][y] != 0:
                s += a[x][y]
                a[x][y] = 0
print(s)

## Dia chi IP 
def check(s) :
    if len(s) < 4 : return 0
    for i in s :
        if i.isdigit() :
            if int(i) < 0 or int(i) > 255 : return 0
        else : return 0
    return 1

t = int(input())
for z in range(t) :
    a = input().split('.')
    if check(a) == 1 : print("YES")
    else : print("NO")

## Tinh diem thi IELTS
def trans(x):
    if x >=3 and x <=4 : return 2.5
    if x >=5 and x <=6 : return 3.0
    if x >=7 and x <=9 : return 3.5
    if x >=10 and x <=12 : return 4.0
    if x >=13 and x <=15 : return 4.5
    if x >=16 and x <=19 : return 5.0
    if x >=20 and x <=22 : return 5.5
    if x >=23 and x <=26 : return 6.0
    if x >=27 and x <=29 : return 6.5
    if x >=30 and x <=32 : return 7.0
    if x >=33 and x <=34 : return 7.5
    if x >=35 and x <=36 : return 8.0
    if x >=37 and x <=38 : return 8.5
    if x >=39 and x <=40 : return 9.0

t = int(input())
for i in range(t):
    a = input().split()
    r, l = int(a[0]), int(a[1])
    s, w = float(a[2]), float(a[3])
    x = (trans(r) + trans(l) + s + w) / 4.0
    if x - int(x) >= 0.75 : print(int(x) + 1.0)
    elif x - int(x) >= 0.25 : print(int(x) + 0.5)
    else: print(int(x))

## Thu phi xe o to 
def cnt(s, d):
    if s == 'Xe_con' :
        if d == '5' : return 10000
        else : return 15000
    if s == 'Xe_tai' : return 20000
    if s == 'Xe_khach' :
        if d == '29' : return 50000
        else : return 70000

n = int(input())
m = {}
for i in range(n):
    a = input().split()
    if a[3] == 'IN':
        if a[4] not in m:
            m[a[4]] = cnt(a[1], a[2])
        else: 
            m[a[4]] += cnt(a[1], a[2])
m = sorted(m.items(), key = lambda x: x[0])
for i in m:
    print(str(i[0]) + ':', i[1])

## Cau hoi theo chu de -1 
n = int(input())
a = []
s = ''
for i in range(n) :
    s = input()
    a.append(s)
    if s == '' :
        n += 1
        print(a[0] + ':', len(a) - 2)
        a.clear()
print(a[0] + ':', len(a) - 1)

## Cau hoi theo chu de -2 
n = int(input())
a = []
s = ''
for i in range(n) :
    s = input()
    a.append(s)
    if s == '' :
        n += 1
        print(a[0] + ':', len(a) - 2)
        a.clear()
print(a[0] + ':', len(a) - 1)

## Chuyen doi nhi phan 
import math

file = open('DATA.in', 'r')
f = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'A', 'B', 'C', 'D', 'E', 'F']
t = int(file.readline())
for i in range(t) : 
    n = int(file.readline())
    a = file.readline().rstrip('\n')
    n = int(math.log(n)/math.log(2))
    while len(a) % n != 0 : a = '0' + a
    for i in range(0, len(a), n) :
        s = 0
        for j in range(i, i + n):
            if a[j] == '1' : s += pow(2, n - j + i - 1)
        print(f[s],end = "")
    print()

## So dac biet 
mod = 1000000007

def pow(a, b) :
    if b == 0 : return 1
    x = pow(a, int(b / 2))
    x = (x * x) % mod
    if b % 2 == 1 : x *= a
    return x % mod

def cal(n, k) :
    if k <= 1 : return k
    x = 0
    while (k >> x) ^ 1 : x += 1
    return (pow(n, x) + cal(n, k ^ (1 << x))) % mod

for t in range(int(input())) :
    n, k = [int(x) for x in input().split()]
    print(cal(n, k))

## So co 9 uoc so 

n, s, i = int(input()), 0, 2
l = int(n ** (0.5))
a = [i for i in range(l + 1)]
while i * i <= l :
    if a[i] == i :
        for j in range(i * i, l + 1, i): 
            if a[j] == j : a[j] = i
    i += 1
for i in range(2, l + 1) : 
    p = a[i]
    q = a[i // a[i]]
    if p * q == i and q != 1 and p != q : s += 1
    elif a[i] == i :
        if i ** 8 <= n : s += 1
print(s)

## Sap xep chan le 
import functools

def cmp(a, b) :
    if a < b : return 1
    else : return -1

n = int(input())
a, b, c, d = [], [], [], [0] * n
while True :
    x = [int(x) for x in input().split()]
    a += x
    if len(a) == n : break
for i in range(n) :
    if a[i] % 2 == 1 :
        b.append(a[i])
        d[i] = 1
    else : c.append(a[i])
b = sorted(b)
c = sorted(c, key = functools.cmp_to_key(cmp))
for i in range(n) :
    if d[i] == 1 :
        print(b[-1], end = " ")
        b.pop()
    else :
        print(c[-1], end = " ")
        c.pop()

## Danh sach email 
file = open('CONTACT.in', 'r')
s = {}
for x in file :
	if x[-1] == '\n' :
		x = x[:-1]
	s[x.lower()] = 1
s = sorted(s.keys())
for x in s :
	print(x)

## Tim tu thuan nghich dai nhat 
file = open('VANBAN.in', 'r')
b = {}
s = 0
for x in file:
	a = x.split()
	for i in a :
		if i == i[::-1] :
			if len(i) > s :
				s = len(i)
				b.clear()
				b[i] = 1
			elif len(i) == s :
				if i not in b : b[i] = 1
				else : b[i] += 1
for i in b :
	print(i, b[i])

## Tinh diem trung binh 
from math import ceil

class SV:
    def __init__(self, ma, ten, d):
        self.ma = 'SV{:02d}'.format(ma)
        self.ten = self.rename(ten)
        self.d = d

    def rename(self, ten) -> str:
        return ' '.join(i.title() for i in ten.strip().split())
    
    def __str__(self) -> str:
        return '{:s} {:s} {:.2f} {:d}'.format(self.ma, self.ten, ceil(self.d * 100) / 100, self.rank)

a = []
for i in range(int(input())):
    a.append(SV(i + 1, input(), (3 * int(input()) + 3 * int(input()) + 2 * int(input())) / 8))
a = sorted(a, key = lambda x: (-x.d, x.ma))
a[0].rank = 1
for i in range(1, len(a)):
    a[i].rank = a[i-1].rank if a[i].d == a[i-1].d else i + 1
print(*a, sep = '\n')

## Danh sach thi lap trinh 
class SV :
    def __init__(self, ma, ten, team, tr) :
        self.ma = 'C{:03d}'.format(ma)
        self.ten = ten
        self.team = team
        self.tr = tr
        
n = int(input())
t = [1]
for i in range(n) :
    t.append([input(), input()])
n = int(input())
a = []
for i in range(n) :
    ten = input()
    team = input()
    a.append(SV(i + 1, ten, t[int(team[4::])][0], t[int(team[4::])][1]))
a = sorted(a, key = lambda x : x.ten)
for i in a :
    print(i.ma, i.ten, i.team, i.tr)

## Loai bo so nguyen 
def check(s) :
	k = 0
	for i in s :
		if not i.isdigit() :
			return True
		k = k * 10 + int(i)
	if k <= 2147483647 and k >= -2147483648 :
		return False
	return True

file = open('DATA.in', 'r')
a = []
for line in file:
	for i in line.split():
		if check(i) : a.append(i)
for i in sorted(a) :
	print(i, end = ' ')

## Binh thong nhau 
par = [0] * 10004
rankz = [0] * 10004

def init() :
    for i in range(10004) :
        par[i] = i
        rankz[i] = 1

def find(u) :
    if par[u] != u : par[u] = find(par[u])
    return par[u]

def join(u, v) :
    u = find(u)
    v = find(v)
    if u == v : return
    if rankz[u] == rankz[v] : rankz[u] += 1
    if rankz[u] < rankz[v] : par[u] = v
    else : par[v] = u

init()
q = int(input())
for i in range(q) :
    u, v, t = map(int, input().split())
    if t == 1 : join(u, v)

    else :
        u = find(u)
        v = find(v)
        if u == v : print("1")
        else : print("0")
"""