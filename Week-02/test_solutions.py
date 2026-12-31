from solutions import second_largest,move_zeros,first_unique,anagrams,missing_number

cases=[
    (second_largest,[([8,4,8,6],6),([-8,-1,-3],-3),([4,4],None),([],None)]),
    (move_zeros,[([0,3,0,1,7],[3,1,7,0,0]),([0,0],[0,0]),([-1,3],[-1,3]),([],[])]),
    (first_unique,[("swiss","w"),("aabb",None),("aab","b"),("",None)]),
    (missing_number,[([1,2,5,4],3),([2,3],1),([1,2,3],4),([],1)])
]

if __name__=="__main__":
    total=0
    for function,tests in cases:
        for data,expected in tests:
            assert function(data)==expected,(function.__name__,data)
            total+=1
        print("PASS",function.__name__,len(tests),"cases")

    pairs=[("Dormitory","Dirty room",True),("aab","abb",False),
           ("ABC","cab",True),("","",True)]
    for a,b,expected in pairs:
        assert anagrams(a,b)==expected,(a,b)
        total+=1
    print("PASS anagrams",len(pairs),"cases")
    print("Total passed:",total)
