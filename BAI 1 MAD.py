# Problems
#1
def next_string(s):
    A = ['a', 'b', 'c']
    s = list(s)
    i = len(s) - 1
    while i >= 0:
        if s[i] != 'c':
            s[i] = A[A.index(s[i])+1]
            for j in range(i+1, len(s)):
                s[j] = 'a'
            return ''.join(s)
        i -= 1
    return 'a' * (len(s) + 1)
# Phần main 1
if __name__ == "__main__":
    test = ['abbca', 'acbba', 'bbcaa']
    for s in test:
        result = next_string(s)
        print(f"{s} -> {result}")
        
        
    
#2
def prev_string(s):
    A = ['a', 'b', 'c']
    s = list(s)
    i = len(s) - 1
    while i >= 0:
        if s[i] != 'c':
            s[i] = A[A.index(s[i])+1]
            for j in range(i+1, len(s)):
                s[j] = 'a'
            return ''.join(s)
        i -= 1
    return None
# Phần main 2
if __name__ == "__main__":
    test_cases = ['a', 'b', 'c', 'ba', 'bb', 'bc']
    for s in test_cases:
        result = prev_string(s)
        print(f"{s} -> {result}")

    

#3
def count_after(s):
    n = len(s)
    total = 3**n
    rank = 0
    for i in range(n):
        if s[i] == 'b':
            rank += 1 * (3 ** (n - i - 1))
        elif s[i] == 'c':
            rank += 2 * (3 ** (n - i - 1))
    return total - rank - 1

#4

def contains_substring(n, sub):
    from itertools import product

    A = ['a', 'b', 'c']
    count = 0

    for p in product(A, repeat=n):
        t = ''.join(p)
        if sub in t:
            count += 1

    return count
#Main3,4
if __name__ == "__main__":
    s = "abc"
    print("Chuỗi s =", s)
    print("Số chuỗi đứng sau s:", count_after(s))

    n = 4
    sub = "ab"
    print("\nĐộ dài n =", n)
    print("Chuỗi con =", sub)
    print("Số chuỗi chứa chuỗi con:", contains_substring(n, sub))







    
    
    
    
    
    














