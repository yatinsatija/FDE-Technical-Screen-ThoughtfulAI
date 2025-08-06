def sort(width, height, length, mass):
    # this function sorts packages into different stacks
    # had to figure out the logic from the problem description
    
    # first calculate the volume by multiplying all dimensions
    volume = width * height * length
    
    # check if package is bulky
    is_bulky = False
    if(volume >= 1000000 or max(width,height,length)>=150):
        is_bulky=True
        
    # check if package is heavy
    is_heavy = False
    if mass >= 20:
        is_heavy = True
    
    # now decide which stack to put it in
    # if both bulky and heavy -> reject it
    if is_bulky == True and is_heavy == True:
        return "REJECTED"
    
    # if either bulky or heavy (but not both) -> special handling
    if is_bulky == True or is_heavy == True:
        return "SPECIAL"
    
    # if neither bulky nor heavy -> standard
    return "STANDARD"


# some test cases to make sure it works
def test_function():
    print("Testing the function...")
    
    # test case 1: small package
    result1 = sort(10, 10, 10, 5)
    print("Test 1 - small package:", result1)
    
    # test case 2: big volume
    result2 = sort(100, 100, 100, 10)  
    print("Test 2 - big volume:", result2)
    
    # test case 3: heavy package
    result3 = sort(50, 50, 50, 25)
    print("Test 3 - heavy package:", result3)
    
    # test case 4: big dimension
    result4 = sort(200, 10, 10, 5)
    print("Test 4 - one big dimension:", result4)
    
    # test case 5: both big and heavy
    result5 = sort(200, 200, 200, 50)
    print("Test 5 - big and heavy:", result5)
    
    # test case 6: exactly at volume limit
    result6 = sort(100, 100, 100, 15)
    print("Test 6 - exactly 1000000 volume:", result6)
    
    # test case 7: exactly at dimension limit
    result7 = sort(150, 50, 50, 10)
    print("Test 7 - exactly 150cm dimension:", result7)
    
    # test case 8: exactly at weight limit
    result8 = sort(80, 80, 80, 20)
    print("Test 8 - exactly 20kg weight:", result8)
    
    # test case 9: just under all limits
    result9 = sort(149, 149, 149, 19.9)
    print("Test 9 - just under limits:", result9)
    
    # test case 10: super tiny package
    result10 = sort(1, 1, 1, 0.5)
    print("Test 10 - tiny package:", result10)
    
    # test case 11: long skinny package
    result11 = sort(200, 5, 5, 8)
    print("Test 11 - long skinny package:", result11)
    
    # test case 12: heavy but small package  
    result12 = sort(30, 30, 30, 50)
    print("Test 12 - heavy but small:", result12)


def test_edge_cases():
    print("\nTesting edge cases...")
    
    # edge case 1: zero dimensions
    result1 = sort(0, 0, 0, 0)
    print("Edge 1 - all zeros:", result1)
    
    # edge case 2: negative values
    result2 = sort(-10, -10, -10, -5)
    print("Edge 2 - negative values:", result2)
    
    # edge case 3: really huge numbers
    result3 = sort(1000, 1000, 1000, 1000)
    print("Edge 3 - massive package:", result3)
    
    # edge case 4: decimal values close to limits
    result4 = sort(149.99, 149.99, 149.99, 19.99)
    print("Edge 4 - close to limits:", result4)
    
    # edge case 5: exactly at limits with decimals
    result5 = sort(150.0, 1.0, 1.0, 20.0)
    print("Edge 5 - exact limits with decimals:", result5)
    
    # edge case 6: one dimension is zero
    result6 = sort(0, 100, 100, 10)
    print("Edge 6 - one dimension zero:", result6)
    
    # edge case 7: very small decimals
    result7 = sort(0.1, 0.1, 0.1, 0.1)
    print("Edge 7 - very small decimals:", result7)



if __name__ == "__main__":
    # run all the tests when this file is executed
    test_function()
    test_edge_cases()