def func(s,l):
    ns = ''
    for i in s:
        if i!= l:
            ns = ns + i
            print(i,end='')
                
    
    
string = input('please enter a word: ')
letter = input('please enter a letter: ')
func(string,letter)