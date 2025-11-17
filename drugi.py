
def variable_1(a, b):
    raznitsa = len(a) - len(b)
    result = ' '                  
    if raznitsa == 0:
        for i in range(len(a)):                 #ord('a') - to ascii code , chr(65) - to str symbol
            result += chr(abs(ord(a[i]) - ord(b[i])))
    return result

z = variable_1('awsd', 'asdw')
print(z)