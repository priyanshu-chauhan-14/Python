list1 = [2,6,4,8,9,5,3,7]
def largest_three(list1):
    first = list1[0]
    second = 0
    third = 0
    for i in range(len(list1)):
        if(first<list1[i]):
            third = second
            second = first
            first = list1[i]
        elif second<list1[i]:
            third = second
            second = list1[i]
        elif third<list1[i]:
            third = list1[i]
    return third

print(f"The  third largest number is {largest_three(list1)}")