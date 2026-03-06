class SymbolInfo:
    def __init__(self, name, type_val, size, dimension, line_of_code, address):
        self.name = name
        self.type = type_val
        self.size = size
        self.dimension = dimension
        self.line_of_code = line_of_code
        self.address = address
        self.next = None 


class SymbolTable:
    
    def __init__(self, max_size=10):
        self.MAX = max_size
        self.table = [None] * self.MAX
    
    def getHashKey(self, name):

        hash_value = 0
        for char in name:
            hash_value += ord(char)
        return hash_value % self.MAX
    
    def insert(self, name, type_val, size, dimension, line_of_code, address):
        if self.search(name):
            print(f"Symbol '{name}' already exists in the symbol table!")
            return False
        
        new_symbol = SymbolInfo(name, type_val, size, dimension, line_of_code, address)
        
        index = self.getHashKey(name)
        
        if self.table[index] is None:
            self.table[index] = new_symbol
        else:
            new_symbol.next = self.table[index]
            self.table[index] = new_symbol
        
        print(f"Inserted '{name}' at index {index}")
        return True
    
    def search(self, name):
        index = self.getHashKey(name)
        current = self.table[index]
        
        while current is not None:
            if current.name == name:
                return current
            current = current.next
        
        return None
    
    def delete(self, name):
        index = self.getHashKey(name)
        current = self.table[index]
        prev = None
        
        while current is not None:
            if current.name == name:
                if prev is None:
                    self.table[index] = current.next
                else:
                    prev.next = current.next
                print(f"Deleted '{name}' from index {index}")
                return True
            prev = current
            current = current.next
        
        print(f"Symbol '{name}' not found!")
        return False
    
    def update(self, name, type_val=None, size=None, dimension=None, line_of_code=None, address=None):

        symbol = self.search(name)
        
        if symbol is None:
            print(f"Symbol '{name}' not found!")
            return False
     
        if type_val is not None:
            symbol.type = type_val
        if size is not None:
            symbol.size = size
        if dimension is not None:
            symbol.dimension = dimension
        if line_of_code is not None:
            symbol.line_of_code = line_of_code
        if address is not None:
            symbol.address = address
        
        print(f"Updated '{name}'")
        return True
    
    def show(self):
        print("\n" + "="*80)
        print("SYMBOL TABLE")
        print("="*80)
        print(f"{'Index':<8}{'Name':<12}{'Type':<12}{'Size':<8}{'Dimension':<12}{'Line':<8}{'Address'}")
        print("-"*80)
        
        empty = True
        for i in range(self.MAX):
            current = self.table[i]
            if current is not None:
                empty = False
                while current is not None:
                    print(f"{i:<8}{current.name:<12}{current.type:<12}{current.size:<8}{current.dimension:<12}{current.line_of_code:<8}{current.address}")
                    current = current.next
        
        if empty:
            print("(Empty table)")
        print("="*80 + "\n")


def parse_tuple_input(input_string):
    parts = [part.strip() for part in input_string.split(',')]
    
    if len(parts) != 6:
        print(f"Error: Expected 6 elements, got {len(parts)}")
        return None
    
    return tuple(parts)


def main():
    symbol_table = SymbolTable(max_size=10)
    
    print("="*80)
    print("SYMBOL TABLE PROGRAM")
    print("="*80)
    print("\nInput format: name, type, size, dimension, line, address")
    print("Examples:")
    print("  x, ID, 2, 1, 5, 0x0FF")
    print("  arr, ID, 10, 5, 10, 0x1D3")
    print("="*80)
    
    while True:
        print("\n--- Symbol Table Menu ---")
        print("1. Insert (tuple input)")
        print("2. Search")
        print("3. Delete")
        print("4. Update (tuple input)")
        print("5. Show")
        print("6. Exit")
        
        choice = input("\nEnter your choice: ")
        
        if choice == '1':
            print("\nEnter symbol as tuple (name, type, size, dimension, line, address):")
            print("Example: x, ID, 2, 1, 5, 0x0FF")
            tuple_input = input("> ")
            
            result = parse_tuple_input(tuple_input)
            if result:
                name, type_val, size, dimension, line_of_code, address = result
                symbol_table.insert(name, type_val, size, dimension, line_of_code, address)
        
        elif choice == '2':
            name = input("Enter name to search: ")
            result = symbol_table.search(name)
            if result:
                print(f"\nFound '{name}':")
                print(f"  Type: {result.type}")
                print(f"  Size: {result.size}")
                print(f"  Dimension: {result.dimension}")
                print(f"  Line: {result.line_of_code}")
                print(f"  Address: {result.address}")
            else:
                print(f"Symbol '{name}' not found!")
        
        elif choice == '3':
            name = input("Enter name to delete: ")
            symbol_table.delete(name)
        
        elif choice == '4':
            print("\nEnter updated symbol as tuple (name, type, size, dimension, line, address):")
            print("Example: x, INT, 4, 1, 5, 0x0FF")
            tuple_input = input("> ")
            
            result = parse_tuple_input(tuple_input)
            if result:
                name, type_val, size, dimension, line_of_code, address = result
                symbol_table.update(name, type_val, size, dimension, line_of_code, address)
        
        elif choice == '5':
            symbol_table.show()
        
        elif choice == '6':
            print("Exiting...")
            break
        
        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
