#names=['hanna','tsion','fenet','blen','hero']
names=list()
names=['hanna','alex','abel','yakob','micky']
#list unpacking
first,second,*third =names
print(third)
print(type(names))
#count the element
print(len(names))
#negative indexing starts from -1
print(names[-5])
#slicing
new_lsit=names[-4:-2]
print(new_lsit)
#modifying(updating)
names[0]='alem'
print(names)
#checking element in a list
print('hanna' in names)
#add new element
names.append('hanna')
print(names)
# inserting element at  spcific index
names.insert(2,'kal')
print(names)
#remove the last element
names.pop()
print(names)
#remove
names.remove('micky')
print(names)
#copying
new_list1=names.copy()
print(new_list1)

numbers=[45,46,6,7]
newest_list=numbers+names # joining list
print(newest_list)
#count the elements
print(newest_list.count(4))
#finding an index
index=names.index('alem')
print(names.revers())
#sort thr list
print(names.sort())




