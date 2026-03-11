#!/usr/bin/env python3
"""lru - LRU cache implementation. Zero deps."""
import sys,collections
class LRU:
    def __init__(s,cap=128):s.cache=collections.OrderedDict();s.cap=cap
    def get(s,k):
        if k in s.cache:s.cache.move_to_end(k);return s.cache[k]
        return None
    def put(s,k,v):
        if k in s.cache:s.cache.move_to_end(k)
        s.cache[k]=v
        if len(s.cache)>s.cap:s.cache.popitem(last=False)
    def __repr__(s):return f'LRU({dict(s.cache)})'
def main():
    cap=int(sys.argv[1]) if len(sys.argv)>1 else 5
    c=LRU(cap);print(f'LRU cache (cap={cap}). Commands: get K, put K V, show, quit')
    for line in sys.stdin:
        parts=line.strip().split()
        if not parts:continue
        if parts[0]=='put':c.put(parts[1],parts[2]);print(f'  OK [{len(c.cache)}/{c.cap}]')
        elif parts[0]=='get':print(f'  {c.get(parts[1])}')
        elif parts[0]=='show':print(f'  {c}')
        elif parts[0] in('q','quit'):break
if __name__=='__main__':main()
