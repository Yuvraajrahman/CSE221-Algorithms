input1 = open("/home/yuv/Desktop/Lab Assignments/lab1/input.txt", "r")
output1 = open("/home/yuv/Desktop/Lab Assignments/lab1/output.txt", "w")

p = 0
p2 = 0
p_odd = 0
p_even = 0
null1 = 0
    
for str_in in input1:
    
    scan = list(str_in.split(' '))
    output = ''
    srt  = scan[0]
    str2 = scan[1]
    is_palidrome = True
    
    
    if '.' not in srt :
        if int(scan[0]) %2 ==0:
            output+= scan[0] + 'has even parity '
            p_even += 1
            
        else:
            output += scan[0] + 'has odd parity '  
            p_odd += 1

        
    else:  
        output += scan[0] + 'cannot have parity '
        null1 += 1    
    
    
    str2 = str2.strip()
    if str2 == '':
        is_palidrome = False
    else:
        len1 = len(str2)
        
        for j in range(0, int(len1/2)):
            if  str2[j] != str2[len1-1-j]:
                is_palidrome = False
                
                
    if is_palidrome is False:
        output += 'and '+ str2 +' is not a  palidrome\n'
        p2 += 1
        
    else:
        output +=' and '+ str2 + ' is a palidrome\n'
        p += 1
    
    output1.write(output)

    
input_data = open("record.txt", "w")
input_data.write("Percentage of odd parity: ")
percentage_odd = (int(p_odd * 100 / (p_odd +p_even + null1)))
input_data.write(str(percentage_odd))
input_data.write("%\n")

input_data.write("Percentage of even  parity: ")
percentage_even = int(p_even * 100 /(p_odd +p_even +null1))
input_data.write(str(percentage_even))
input_data.write("%\n")

input_data.write("Percentage of no parity: ")
n_parity = int(null1 *100 /(p_odd +p_even +null1))
input_data.write(str(n_parity))
input_data.write("%\n")

input_data.write("Percentage of  palidrome: ")
percentage_palindrome = int(p*100/ (p +p2))
input_data.write(str(percentage_palindrome))
input_data.write("%\n")

input_data.write("Percentage of non-palidrome: ")
input_data.write(str(int(p2*100/(p+p2))))
input_data.write("%\n")