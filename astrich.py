n = int(input("Enter the number: "))
st=''
for i in range(1,n+1,2):
    for j in range(i):
        st+='*'
    st+='\n'
print(st)