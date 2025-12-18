def convert_seq_to_conditions(arr):
    '''
    num >= 50 and 짝수 -> num // 2
    num < 50 and 홀수 -> num * 2
    '''
    result = []
    for num in arr:
        if num >= 50 and num % 2 == 0:
            result.append(num // 2)
        elif num < 50 and num % 2 != 0:
            result.append(num * 2)
        else:
            result.append(num)
    return result

# print(convert_seq_to_conditions([1, 2, 3, 100, 99, 98]))

def convert_seq_to_conditions2(arr):
    '''
    num >= 50 and 짝수 -> num // 2
    num < 50 and 홀수 -> num * 2 + 1
    x번 반복한 결과 -> arr(x) = arr(x + 1) 중 가장 작은 값
    '''
    x = 0
    while True:
        result = []
        for num in arr:
            if num >= 50 and num % 2 == 0:
                result.append(num // 2)
            elif num < 50 and num % 2 != 0:
                result.append(num * 2 + 1)
            else:
                result.append(num)
                
        if result == arr:
            return x
        
        arr = result
        x += 1

# print(convert_seq_to_conditions2([1, 2, 3, 100, 99, 98]))

def make_one(num_list):
    '''
    짝수: num // 2
    홀수: (num - 1) // 2
    '''
    count = 0
    for num in num_list:
        while num != 1:
            if num % 2 == 0:
                num = num // 2
                count += 1
            else:
                num = (num - 1) // 2
                count += 1
    return count

# print(make_one([12, 4, 15, 1, 14]))

import math
def operation_based_on_length(num_list):
    return sum(num_list) if len(num_list) >= 11 else math.prod(num_list)

# print(operation_based_on_length([3, 4, 5, 2, 5, 4, 6, 7, 3, 7, 2, 2, 1]))
# print(operation_based_on_length([2, 3, 4, 5]))

def find_str(myString, pat):
    return 1 if pat.lower() in myString.lower() else 0
    
print(find_str("AbCdEfG", "aBc"))
print(find_str("aaAA", "aaaaa"))