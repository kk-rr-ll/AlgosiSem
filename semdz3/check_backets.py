from collections import deque

def check_brackets_queue(text):
    brackets_map = {
        '(': ')',
        '[': ']',
        '{': '}'
    }
    
    queue = deque()
    
    for char in text:
        if char in brackets_map:  
            queue.append(char)
        elif char in brackets_map.values(): 
            if not queue:  
                return False
            
            last_open = queue.pop()  
            if brackets_map[last_open] != char:
                return False
    
    return len(queue) == 0

def main():
    print("({[]})", check_brackets_queue("({[]})"))
    print("({)}", check_brackets_queue("({)}"))
    print("{}", check_brackets_queue("{}"))
    print("{", check_brackets_queue("{"))
    print("", check_brackets_queue(""))

if __name__ == "__main__":
    main()