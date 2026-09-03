def mutable_default(x, params={}):
    if x is not 0:
        params[x] = x
    return params


print(mutable_default(1))
print(mutable_default(2))
print(mutable_default(3))
print(mutable_default(1))
print(mutable_default("asdf"))
print(mutable_default(1))
print(mutable_default("power"))
print(mutable_default(1091238409))
print(mutable_default(11234))
print(mutable_default(33331))

