cars = [
    {'id': 1, 'type': 'o to', 'owner': 'Minh Khôi'},
    {'id': 2, 'type': 'xe máy', 'owner': 'Nguyễn Minh'}
]

while True:
    choice = input(
        '''
=========================================
    QUẢN LÝ BÃI XE - SMART PARKING
=========================================
1. thêm mới xe vào bãi
2. hiển thị danh sách xe trong bãi
3. xóa xe khỏi bãi (khi xe ra)
4. thoát chương trình
==========================================
nhập lựa chọn của bạn (1- 4): '''
    )
    
    if choice == '1':
        is_space = False
        id_input = input('nhập id: ')
        type_input = input('nhập loại xe: ')
        if type_input == '':
            print('loại xe không được để trống')
            is_space = True
        
        if not is_space:
            owner_input = input('nhập chủ xe: ')
            if owner_input == '':
                print('chủ xe không được để trống')
                is_space = True

        if not is_space:
            cars.append(
                [{
                    'id': id_input,
                    'type': type_input,
                    'owner': owner_input 
                }]
            )
                
    elif choice == '2':
        print('---------------------------------------------------')
        header = f"{'ID':<5}| {'Loại xe':<15}| {'Chủ xe':<25}|"
        print(header)
        print("-"*len(header))

        for index,value in enumerate(cars):
            print(f"{value['id']:<5}| ",end='')
            print(f"{value['type']:<15}| ",end='')
            print(f"{value['owner']:<25}| ")
        
        print("-"*len(header))
        
    elif choice == '3':
        print("lựa chọn 2")
        
        
    elif choice == '4':
        print("thoát chương trình")
        break
    
    else:
        print("lựa chọn không hợp lệ vui lòng nhập lại")
        




    
