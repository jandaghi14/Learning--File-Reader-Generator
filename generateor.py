def line_reader(filename):
    with open(filename , "r") as file:
        for line in file:
            yield line
    
    
def filtered_reader(filename, keyword):
        for line in line_reader(filename):
            if keyword in line:
                yield line
    
def numbered_reader(filename):
        for index , line in enumerate(line_reader(filename),1):
            yield index , line
if __name__ == "__main__":
    gen = line_reader('test.txt')
    for line in gen:
        print(line)
    
    gen = filtered_reader("test.txt" , "hope")
    for line in gen:
        print(line)
    
    gen = numbered_reader("test.txt")
    for i in gen:
        print(i)
    
    
    