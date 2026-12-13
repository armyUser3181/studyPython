
def per():
    print('enter:', end=' ')
    input_1 = input()
    input_2 = []
    temp = ''
    for ch in input_1:
        if ch in ' \n':
            0
        elif ch in '1234567890':
            temp += ch
        elif temp != '':
            input_2.append(temp)
            input_2.append(ch)
            temp = ''
        else:
            input_2.append(ch)

    if temp != '':
        input_2.append(temp)
        temp = ''
    print( '받은 수식의 상태: ' + ''.join(input_2) )

    max = lambda : len(input_2)

    index = 0
    value = ''

    def insert_3():
            nonlocal input_2
            nonlocal index
            if index + 1 >= max():
                print('error arg range out')
                exit(-1)
            yield 0
            input_2.pop(index-1)
            input_2.pop(index-1)
            input_2.pop(index-1)
            input_2.insert(index-1, str(value))
            index -= 1
            yield 1
            return
    
    def arg_function():
        yield {'insert': insert_3, 'code': '*/%'}
        yield {'insert': insert_3, 'code': '+-'}
        return
    
    
    for arg in arg_function():
        index = 0
        value = ''
        while index < max() :
            value = input_2[index]
            insert = arg['insert']()
            if( value in arg['code'] ):
                next(insert)
                match value:
                    case '+':
                        value = float(input_2[index-1]) + float(input_2[index+1])
                        next(insert)
                    case '-':
                        value = float(input_2[index-1]) - float(input_2[index+1])
                        next(insert)
                    case '*':
                        value = float(input_2[index-1]) * float(input_2[index+1])
                        next(insert)
                    case '/':
                        if input_2[index+1] == '0':
                            print('error: x / zero')
                            exit(-1)
                        value = float(input_2[index-1]) / float(input_2[index+1])
                        next(insert)
                    case '%':
                        value = float(input_2[index-1]) % float(input_2[index+1])
                        next(insert)
            index += 1

    for index, value in enumerate(input_2):
        for index_0, value_0 in enumerate(value[::-1]):
            if value_0 == '.':
                input_2[index] = input_2[index][: len(input_2[index]) - index_0 - 1 ]
            elif value_0 != '0':
                break


    print( '받은 수식의 상태: ' + ''.join(input_2) )
    


per()