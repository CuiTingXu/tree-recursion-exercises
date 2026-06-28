def ANON(TREE):
    """
    将树的所有叶子节点替换为'?'
    叶子节点：非tuple对象
    内部节点：tuple，递归处理每个子树
    """
    if type(TREE) is tuple:
        return tuple(ANON(subtree) for subtree in TREE)
    else:
        return '?'


def TREE_HEIGHT(TREE):
    """
    计算树的高度
    高度定义：从根节点到最远叶子节点的最长路径长度
    """
    if type(TREE) is tuple:
        return 1 + max(TREE_HEIGHT(subtree) for subtree in TREE)
    else:
        return 0


def TREE_ORDER(TREE):
    """
    对有序树进行后序遍历，返回包含所有数字的元组
    有序树定义：数字n 或 元组(L, m, R)
    后序遍历：左子树 -> 右子树 -> 根节点
    """
    if type(TREE) is not tuple:
        return (TREE,)
    
    if len(TREE) != 3:
        raise ValueError(f"有序树的非叶子节点必须是三元组 (L, m, R)，实际得到 {TREE}")
    
    L, m, R = TREE
    return TREE_ORDER(L) + TREE_ORDER(R) + (m,)


# ==================== 测试代码 ====================

print("=" * 70)
print("函数测试")
print("=" * 70)

# ANON 测试
print("\n【ANON 函数测试】")
print(f"ANON(42) = {repr(ANON(42))}")
print(f"ANON('FOO') = {repr(ANON('FOO'))}")
print(f"ANON(((('L', 'E'), 'F'), 'T')) = {repr(ANON(((('L', 'E'), 'F'), 'T')))}")
print(f"ANON((5, 'FOO', 3.1, -0.2)) = {repr(ANON((5, 'FOO', 3.1, -0.2)))}")
print(f"ANON((1, ('FOO', 3.1), -0.2)) = {repr(ANON((1, ('FOO', 3.1), -0.2)))}")
print(f"ANON((((1, 2), ('FOO', 3.1)), ('BAR', -0.2))) = {repr(ANON((((1, 2), ('FOO', 3.1)), ('BAR', -0.2))))}")
print(f"ANON(('R', ('I', ('G', ('H', 'T'))))) = {repr(ANON(('R', ('I', ('G', ('H', 'T'))))))}")

# TREE_HEIGHT 测试
print("\n【TREE_HEIGHT 函数测试】")
print(f"TREE_HEIGHT(1) = {TREE_HEIGHT(1)}")
print(f"TREE_HEIGHT((5, 'FOO', 3.1, -0.2)) = {TREE_HEIGHT((5, 'FOO', 3.1, -0.2))}")
print(f"TREE_HEIGHT((1, ('FOO', 3.1), -0.2)) = {TREE_HEIGHT((1, ('FOO', 3.1), -0.2))}")
print(f"TREE_HEIGHT(('R', ('I', ('G', ('H', 'T'))))) = {TREE_HEIGHT(('R', ('I', ('G', ('H', 'T')))))}")

# TREE_ORDER 测试
print("\n【TREE_ORDER 函数测试】")
print(f"TREE_ORDER(42) = {TREE_ORDER(42)}")
print(f"TREE_ORDER(((1, 2, 3), 7, 8)) = {TREE_ORDER(((1, 2, 3), 7, 8))}")
print(f"TREE_ORDER(((3, 7, 10), 15, ((16, 18, 20), 30, 100))) = {TREE_ORDER(((3, 7, 10), 15, ((16, 18, 20), 30, 100)))}")

print("\n" + "=" * 70)
print("测试完成")
print("=" * 70)