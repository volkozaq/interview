from stack import Stack

def balancing_brackets(bracket_string):
    stack = Stack()
    unbalanced_flag = False
    for bracket in bracket_string:
        if bracket == '(' or bracket == '[' or bracket == '{':
            stack.push(bracket)
        elif bracket == ')' or bracket == ']' or bracket == '}':

            if stack.is_empty():
                unbalanced_flag = True
                print('Closing brackets without opening')
                break
            if bracket == ')' and stack.peek() == '(' or bracket == ']' and stack.peek() == '[' or bracket == '}' and stack.peek() == '{':
                stack.pop()
            else:
                print('Unmatched brackets')
                unbalanced_flag = True
                break
        else:
            print('This is not a bracket')

    if unbalanced_flag:
        print('Несбалансированно')
    else:
        if stack.is_empty():
            print("Сбалансированно")
        else:
            print('Несбалансированно')



br1 = "{}{}{}}{}{}[][][()(())("
br2 = "(((([{}]))))"
br3 = "[([])((([[[]]])))]{()}"
br4 = "{{[()]}}"
br5 = "}{}"
br6 = "{{[(])]}}"
br7 = "[[{())}]"
balancing_brackets(br1)
balancing_brackets(br2)
balancing_brackets(br3)
balancing_brackets(br4)
balancing_brackets(br5)
balancing_brackets(br6)
balancing_brackets(br7)