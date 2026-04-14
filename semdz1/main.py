# Монотонный стэк хранит индексы, возрастают
def next_smaller_element(nums):
    n = len(nums)
    result = [-1] * n
    stack = [] 
    
    for i in range(n):
        while stack and nums[i] < nums[stack[-1]]:
            idx = stack.pop()
            result[idx] = nums[i]
        stack.append(i)
    
    return result

# Стэк хранит значения
def remove_adjacent_duplicates(s):
    stack = []
    
    for ch in s:
        if stack and stack[-1] == ch:
            stack.pop()  
        else:
            stack.append(ch)
    
    return ''.join(stack)

# Стэк хранит значния
def validate_stack_sequences(pushed, popped):
    stack = []
    i = len(pushed) - 1
    
    while not(i == 0):
        stack.append(pushed[i])
        i -= 1
    
    while stack and stack[-1] == popped[i]:
        stack.pop()
        i += 1
    
    return len(stack) == 0

# def validate_stack_sequences(pushed, popped):
#     stack = []
#     pop_idx = 0
    
#     for val in pushed:
#         stack.append(val)
#         while stack and pop_idx < len(popped) and stack[-1] == popped[pop_idx]:
#             stack.pop()
#             pop_idx += 1
    
#     return len(stack) == 0

# Монотонный стэк хранит индексы, возврастают
def circular_next_greater_element(nums):
    n = len(nums)
    result = [-1] * n
    stack = []
    
    for i in range(2 * n):
        curr_idx = i % n
        curr_val = nums[curr_idx]
        
        while stack and curr_val > nums[stack[-1]]:
            idx = stack.pop()
            if result[idx] == -1: 
                result[idx] = curr_val
        
        if i < n:
            stack.append(curr_idx)
    
    return result

if __name__ == "__main__":
    print("=" * 30)
    print("Задача 1")
    print("=" * 30)
    
    test1 = [4, 5, 2, 10, 8]
    result1 = next_smaller_element(test1)
    
    print(f"Вход:  {test1}")
    print(f"Выход: {result1}")
    
    print("=" * 30)
    print("Задача 2")
    print("=" * 30)
    
    test2 = "abbaca"
    result2 = remove_adjacent_duplicates(test2)
    
    print(f"Вход:  \"{test2}\"")
    print(f"Выход: \"{result2}\"")
    
    print("=" * 30)
    print("Задача 3")
    print("=" * 30)
    
    pushed = [1, 2, 3, 4, 5]
    popped1 = [5, 4, 3, 2, 1]
    result3_1 = validate_stack_sequences(pushed, popped1)
    
    print(f"pushed = {pushed}")
    print(f"popped = {popped1}")
    print(f"Выход: {result3_1}")
    
    popped2 = [4, 5, 3, 2, 1]
    result3_2 = validate_stack_sequences(pushed, popped2)
    
    print(f"pushed = {pushed}")
    print(f"popped = {popped2}")
    print(f"Выход: {result3_2}")
    
    popped3 = [4, 3, 5, 1, 2]
    result3_3 = validate_stack_sequences(pushed, popped3)
    
    print(f"pushed = {pushed}")
    print(f"popped = {popped3}")
    print(f"Выход: {result3_3}")
    
    print("=" * 30)
    print("Задача 4")
    print("=" * 30)
    
    test4 = [1, 2, 1]
    result4 = circular_next_greater_element(test4)
    
    print(f"Вход:  {test4}")
    print(f"Выход: {result4}")