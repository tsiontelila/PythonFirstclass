password=input('enter password ')
if(password.isdigit()):
    print('password must contain alphabet')
elif(password.isalpha()):
    print('password must contain numbers')
elif(password.isupper()):
    print('password must contain lowercase')
elif(password.islower()):
    print('password must contain uppercase')        
else:
    print('password saved successfully')    
