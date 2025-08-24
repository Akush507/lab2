# Write a program to simulate a basic stack and queue using a list. Provide options to
# push, pop (stack), enqueue, and dequeue (queue).

stack =[10, 20, 30, 40, 50, 60]
queue = [100, 200,300,400,500,600]

print(f"your stack is {stack}\nyour queue is {queue}")
print("choose your option:\n    1 for push\n    2 for pop\n    3 for enque\n    4 for dequeu")
num = int(input("Enter your choise here:  "))

match num:
    case 1:
        num = int(input("enter the item you want to push into the stack"))
        stack.append(num)
        print(f"stack: {stack}")

    case 2:
        if stack:
            popped = stack.pop()
            print(f"popped value from stack is{popped}")
            print(f"stack: {stack}")
        else:
            print("stack is empty")
    case 3:
        num = int(input("enter the item you want to push into the queue "))
        queue.append(num)
        print(f"queue: {queue}")

    case 4:
        if queue:
            popped = queue.pop(0)
            print(f'Dequeued element from the queue: {popped}')
            print(f"queue: {queue}")
        else:
            print("queue is empty")

    
    case _:
        print("invald choice please choose number from 1-4")