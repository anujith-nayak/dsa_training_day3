def ispal(str):
    op="" 
    for c in str:
        if c.isalnum():
            op=op+c.lower()
    return op==op[::-1]



print(ispal("was it a car or a cat i saw?"))

assert ispal("was it a car or a cat i saw?")==True
print("all passed")