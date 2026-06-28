# Question 1: ANON 
# this function change leaf to ?
# check if tuple first
def ANON(tree):
   
    if type(tree) == tuple:  # check type
        # it's tuple, need process
        lst = []  # create list
        i = 0
        while i < len(tree):  # loop
            tmp = tree[i]
            # call myself
            res = ANON(tmp)
            lst.append(res)  # add to list
            i = i + 1  # don't forget +1
        
        # back to tuple
        result = tuple(lst)
        return result
    else:
        # not tuple, is leaf
        x = '?'  # question mark
        return x

print("Question 1 Test")

a = 42
print("test 1: number")
print("input:", a)
print("result:", ANON(a))
print()

b = 'FOO'
print("test 2: string")
print("input:", b)
print("result:", ANON(b))
print()

c = ((('L', 'E'), 'F'), 'T')
print("test 3: nested tuple")
print("input:", c)
print("result:", ANON(c))
print()

d = (5, 'FOO', 3.1, -0.2)
print("test 4: mix type")
print("input:", d)
print("result:", ANON(d))
print()

e = (1, ('FOO', 3.1), -0.2)
print("test 5: nested mix")
print("input:", e)
print("result:", ANON(e))
print()

f = (((1, 2), ('FOO', 3.1)), ('BAR', -0.2))
print("test 6: deep nested")
print("input:", f)
print("result:", ANON(f))
print()

g = ('R', ('I', ('G', ('H', 'T'))))
print("test 7: chain nested")
print("input:", g)
print("result:", ANON(g))


# Question 2: TREE_HEIGHT
# calc height
# leaf is 0, tuple is max child + 1
def TREE_HEIGHT(t):
 
    if type(t) == tuple:
        # is tuple
        max_h = -999999  # set very small num
        
        for item in t:
            # recursive calc each subtree
            h = TREE_HEIGHT(item)
            # compare
            if h > max_h:
                max_h = h  # update max
            # if not bigger, no change
        
        # add current level
        final = 1 + max_h
        return final
    else:
        # leaf node
        return 0

print("\nQuestion 2 Test")

t1 = 1
print("test 1: single num")
print("TREE_HEIGHT(", t1, ") =", TREE_HEIGHT(t1))

t2 = (5, 'FOO', 3.1, -0.2)
print("test 2: one level tuple")
print("TREE_HEIGHT(", t2, ") =", TREE_HEIGHT(t2))

t3 = (1, ('FOO', 3.1), -0.2)
print("test 3: two levels")
print("TREE_HEIGHT(", t3, ") =", TREE_HEIGHT(t3))

t4 = ('R', ('I', ('G', ('H', 'T'))))
print("test 4: four level chain")
print("TREE_HEIGHT(", t4, ") =", TREE_HEIGHT(t4))


# ==================== Question 3: TREE_ORDER ====================
# post order traversal
# num return direct, tuple split to left mid right
def TREE_ORDER(tree):
    
    # check tuple first
    if type(tree) != tuple:
        # not tuple, is num
        return (tree,)  # wrap tuple
    
    # is tuple, check length
    if len(tree) != 3:
        print("error: must be triple")
        raise ValueError("bad tree")
    
    # get three element
    left = tree[0]
    mid = tree[1]
    right = tree[2]
    
    # process left first
    l_res = TREE_ORDER(left)
    # then right
    r_res = TREE_ORDER(right)
    
    # concat: left + right + mid
    # use + connect tuple
    ans = l_res + r_res
    ans = ans + (mid,)  # add mid
    
    return ans

print("\nQuestion 3 Test")

x1 = 42
print("test 1: single num")
r1 = TREE_ORDER(x1)
print("TREE_ORDER(", x1, ") =", r1)

x2 = ((1, 2, 3), 7, 8)
print("\ntest 2: simple tree")
r2 = TREE_ORDER(x2)
print("TREE_ORDER(", x2, ") =", r2)

x3 = ((3, 7, 10), 15, ((16, 18, 20), 30, 100))
print("\ntest 3: complex tree")
r3 = TREE_ORDER(x3)
print("TREE_ORDER(", x3, ") =", r3)


