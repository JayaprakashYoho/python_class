a=10
b=10.5
c="prakash"
d=[1,2,3,34]
e={"name":"jayaprakash"}
f={10,25,30}
g=(100,200,300)


print(a,type(a))
print(b,type(b))
print(c,type(c))
print(d,type(d))
print(e,type(e))
print(f,type(f))
print(g,type(g))




sales =[12000,0,8500,15000,-200,9800]
total=0
for value in sales:
    if value <= 0:
        print("skipped invalid values",value)
        continue

    total += value
    print("added",value,"total",total)

    if total > 30000:
        break


if total > 30000:
        print("target reached.stopped at",total)

elif total == 30000:
        print("target reached exactly at",total)

else: 
        print("target not reached.total is",total)    

