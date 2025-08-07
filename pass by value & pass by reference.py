#PASS BY VALUE

#function defination
def add(x):
    x=x+5
    print(x)
#function calling
a=10
add(a)
print(a)


#PASS BY REFERENCE

#function defination
def add_ele_list(lst,ele):
    lst.append(ele)
    print("inside function defination:",lst)
l=[1,2,3,4]
ele=10
add_ele_list(l,ele)
print("outside function:",l)
