# ==================== Question 1: ANON ====================

def ANON(TREE):
    # 这个函数要把树里的叶子节点都变成问号
    # 如果是元组的话，就要递归进去找
    # 不是元组就是叶子了，直接返回问号
    
    if type(TREE) is tuple:
        # 创建一个空列表来存结果
        result_list = []
        # 遍历元组里的每一个子节点
        for subtree in TREE:
            # 递归调用自己，把结果加进去
            result_list.append(ANON(subtree))
        # 最后转回元组返回
        return tuple(result_list)
    else:
        # 只要不是元组，就是叶子节点
        return '?'

print("=" * 70)
print("Question 1: ANON Function Test")
print("=" * 70)
print(f"ANON(42) = {repr(ANON(42))}")
print(f"ANON('FOO') = {repr(ANON('FOO'))}")
print(f"ANON(((('L', 'E'), 'F'), 'T')) = {repr(ANON(((('L', 'E'), 'F'), 'T')))}")
print(f"ANON((5, 'FOO', 3.1, -0.2)) = {repr(ANON((5, 'FOO', 3.1, -0.2)))}")
print(f"ANON((1, ('FOO', 3.1), -0.2)) = {repr(ANON((1, ('FOO', 3.1), -0.2)))}")
print(f"ANON((((1, 2), ('FOO', 3.1)), ('BAR', -0.2))) = {repr(ANON((((1, 2), ('FOO', 3.1)), ('BAR', -0.2))))}")
print(f"ANON(('R', ('I', ('G', ('H', 'T'))))) = {repr(ANON(('R', ('I', ('G', ('H', 'T'))))))}")


# ==================== Question 2: TREE_HEIGHT ====================

def TREE_HEIGHT(TREE):
    # 算树的高度
    # 如果是元组，高度就是子节点里最高的那个加1
    # 如果是叶子，高度就是0
    
    if type(TREE) is tuple:
        max_height = 0
        # 遍历所有子树，找最大的高度
        for subtree in TREE:
            h = TREE_HEIGHT(subtree)
            if h > max_height:
                max_height = h
        # 加上当前这一层
        return 1 + max_height
    else:
        # 叶子节点没有子节点
        return 0

print("\n" + "=" * 70)
print("Question 2: TREE_HEIGHT Function Test")
print("=" * 70)
print(f"TREE_HEIGHT(1) = {TREE_HEIGHT(1)}")
print(f"TREE_HEIGHT((5, 'FOO', 3.1, -0.2)) = {TREE_HEIGHT((5, 'FOO', 3.1, -0.2))}")
print(f"TREE_HEIGHT((1, ('FOO', 3.1), -0.2)) = {TREE_HEIGHT((1, ('FOO', 3.1), -0.2))}")
print(f"TREE_HEIGHT(('R', ('I', ('G', ('H', 'T'))))) = {TREE_HEIGHT(('R', ('I', ('G', ('H', 'T')))))}")


# ==================== Question 3: TREE_ORDER ====================

def TREE_ORDER(TREE):
    # 后序遍历有序树，把数字都拿出来
    # 有序树要么是数字，要么是 (L, m, R) 这种三元组
    # 顺序是：左 -> 右 -> 根
    
    if type(TREE) is not tuple:
        # 如果是数字，直接包成元组返回
        return (TREE,)

    # 检查一下是不是三元组，防止出错
    if len(TREE) != 3:
        raise ValueError(f"Ordered tree non-leaf nodes must be a triple (L, m, R), got {TREE}")

    # 解包一下，看着清楚点
    L, m, R = TREE
    
    # 分别算左边和右边的结果
    left_result = TREE_ORDER(L)
    right_result = TREE_ORDER(R)
    
    # 拼起来：左边 + 右边 + 根节点
    return left_result + right_result + (m,)

print("\n" + "=" * 70)
print("Question 3: TREE_ORDER Function Test")
print("=" * 70)
print(f"TREE_ORDER(42) = {TREE_ORDER(42)}")
print(f"TREE_ORDER(((1, 2, 3), 7, 8)) = {TREE_ORDER(((1, 2, 3), 7, 8))}")
print(f"TREE_ORDER(((3, 7, 10), 15, ((16, 18, 20), 30, 100))) = {TREE_ORDER(((3, 7, 10), 15, ((16, 18, 20), 30, 100)))}")

print("\n" + "=" * 70)
print("All Tests Completed")
print("=" * 70)