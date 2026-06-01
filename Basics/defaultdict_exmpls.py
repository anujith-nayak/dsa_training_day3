from collections import defaultdict

# res=defaultdict(list)
# res["a"].append(1)
# print(res)

#if we didnt use the default dict ....it will give the key error...because a isnt initialized
#----------------------------------------------------------------------------------------------------------------------------------------

res=defaultdict(int)
print(res["b"])