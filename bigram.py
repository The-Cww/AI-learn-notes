from random import random
from pathlib import Path
from collections import defaultdict


def read_file(path: Path) -> str:
    """读取文本内容"""
    with open(path, encoding="utf-8") as p:
        words = p.read().splitlines()
    return words


def two_mix(words: list[str]) -> dict[tuple: int]:
    """捞出所有二元组合以及对开头字符和结尾字符特殊二元组合化，进行计数，并按照组合顺序进行排序（(a, a), (a, b),... (b, a), (b, b)...）"""
    count = defaultdict(int)
    for word in words:
        w = ["."] + list(word) + ["."]
        for ch1, ch2 in zip(w, w[1:]):
            count[(ch1, ch2)] += 1
    s_count = sorted(count.items(), key=lambda kv: kv[0])
    return s_count


def to1(s_count: list[(tuple, int)]) -> list[(tuple, float)]:
    """将所有第一位相同的二元组合计数相加，进行概率归一化"""
    p = []
    count = 0
    for i in range(len(s_count)):
        try:
            if s_count[i][0][0] == s_count[i-1][0][0]:
                count = 0
                continue
        except Exception:
            pass
        for j in s_count[i:]:
            if s_count[i][0][0] == j[0][0]:
                count += j[1]        
        for j in s_count[i:]:
            if s_count[i][0][0] == j[0][0]:
                p.append((j[0], j[1] / count))
        count = 0
    return p


def p_len(p: list[(tuple, float)]) -> list[(tuple, float)]:
    """将所有二元组合与概率放到新列表里，每个二元组合与概率都是一个字典"""
    P = []
    count = 0
    for i in range(len(p)):
        try:
            if p[i][0][0] == p[i-1][0][0]:
                count = 0
                continue
        except Exception:
            pass
        for j in p[i:]:
            if p[i][0][0] == j[0][0]:
                count += j[1]
                P.append({j[0]: count})
        count = 0
    return P


def makemore(P: list[dict]) -> str:
    """先随机选定开始字符，再根据上一个字符进行预测下一个字符，直到预测到结尾字符"""
    s = ""
    tmp = random()
    start = None
    for i in P:
        key = list(i.keys())[0]
        if key[0] != ".":
            continue
        if tmp <= i[key]:
            start = key[1]
            break
    s += start
    mid = start
    while True:
        tmp = random()
        for i in P:
            key = list(i.keys())[0]
            if key[0] != mid:
                continue
            if tmp <= i[key]:
                s += key[1]
                mid = key[1]
                break
        if mid == ".":
            print(s.strip("."))
            break


path = Path(input("请输入参照文件路径，目前只支持一行一个名字，且名字只能包含字母，路径连接符请用“/”"))
for i in range(10):
    makemore(p_len(to1(two_mix(read_file(path)))))