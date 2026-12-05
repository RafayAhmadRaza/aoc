

def press_button(number:int,btn:str):
    '''determine which button to press'''

    if btn.strip('[]').isdigit():
        digit = btn.strip('[]')

        if number == 0:
            number= int(digit)

        else:
            str_number = str(number)
            
            result = int(str_number+digit)

            if int(result) > 9999:
                result = str(number)
            
            number= result


    elif btn.strip('[]').startswith('*'):

        digit = btn.strip('[]')[1:]

        if number == 0:
            number= 0

        else:
            result = number*int(digit)

            if result > 9999:
                result= number
            
  
            number = result


    elif btn.strip('[]').startswith('/'):
            digit = btn.strip('[]')[1:]

            if number ==0:
                number= 0
            else:
                number = number//int(digit)


    elif "->" in btn.strip('[]'):
        digits = btn.strip('[]')
        d1 = digits[0]
        d2 = digits[-1]

        str_number = str(number)

        str_number  = str_number.replace(d1,d2)

        number = int(str_number)


    elif "oct" in btn.strip('[]'):
        number = int(oct(number)[2:])

    elif 'bksp' in btn.strip('[]'):
        if len(str(number)) ==1:
            number = 0 
        else:
            str_number = str(number)
            str_number = str_number[:len(str_number)-1]
            number = int(str_number)

    return number
    

path = 'input'

with open(path,'r') as f:
    text = f.readlines()

inpts = [line.strip() for line in text]

ints = inpts[0].split(" ")

print(ints)

reachable = {0}
current = {0}

for i in range(3):
    next_current = set()

    for j in current:
        for k in ints:
            result = press_button(j,k)
            next_current.add(result)
    reachable.update(next_current)
    current = next_current


print(sum(reachable))
print(sorted(reachable))