def second_largest(nums):
    values=sorted(set(nums))
    if len(values)<2:
        return None
    return values[-2]


def move_zeros(nums):
    result=[]
    for n in nums:
        if n!=0:
            result.append(n)
    return result+[0]*(len(nums)-len(result))


def first_unique(word):
    counts={}
    for ch in word:
        counts[ch]=counts.get(ch,0)+1
    for ch in word:
        if counts[ch]==1:
            return ch
    return None


def anagrams(a,b):
    a="".join(a.lower().split())
    b="".join(b.lower().split())
    return sorted(a)==sorted(b)


def missing_number(nums):
    n=len(nums)+1
    return n*(n+1)//2-sum(nums)
