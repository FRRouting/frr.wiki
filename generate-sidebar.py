#!/usr/bin/python3
import re
import os

tree = {}
files = []

for root, directories, filenames in os.walk('.'):
    for filename in filenames: 
        files.append(os.path.join(root,filename))

for fn in files:
    fs = fn.strip().replace(".", "").split("/")[1:]
    cd = tree
    for fa in fs[:-1]:
        if fa not in cd:
            cd[fa] = {}
        cd = cd[fa]
    cd[fs[-1]] = None

def dfs(tree, indent):
    for k, v in tree.items():
        if k == "git":
            continue
        k = k if v is not None else re.sub("rst$", "", k)
        k = k if v is not None else re.sub("md$", "", k)
        k = k.replace("-", " ")
        print(' '*indent*4 + "- [[{}]]".format(k))
        if v is not None:
            dfs(v, indent + 1)

print(tree)
dfs(tree, 0)
    
#for dirpath, dirnames, filenames in os.walk(".", topdown=True):
#    print("dp: {}\ndn: {}\nfn: {}".format(dirpath, dirnames, filenames))
#    paths = dirpath.replace(".", "").split("/")
#    cd = tree
#    for p in paths[]:
#        if p not in cd:
#            cd[p] = {}
#        cd = cd[p]
#    for fn in filenames:
#        if fn not in cd:
#            cd[fn]
