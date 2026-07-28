room = {}
while True:
    print("**********班级管理系统**********")
    print("*         1.添加学生信息       *")
    print("*         2.修改学生信息       *")
    print("*         3.删除学生信息       *")
    print("*         4.查询学生信息       *")
    print("*         5.列出所有学生信息    *")
    print("*         6.统计班级成绩       *")
    print("*         7.退出系统          *")
    print("*******************************")
    oper = input("请输入操作：")
    match oper:
        case "1":
            name = input("请输入学生名字：")
            if name not in room:
                chinese_score = int(input("请输入语文成绩："))
                math_score = int(input("请输入数学成绩："))
                english_score = int(input("请输入英语成绩："))
                print("添加成功")
                room[name] = {"chinese":chinese_score, "math":math_score, "english":english_score}
            else:
                print("该学生已添加")
        case "2":
            name = input("请输入要修改的学生的姓名：")
            if name in room:
                chinese_score = int(input("请输入修改后的语文成绩："))
                math_score = int(input("请输入修改后的数学成绩："))
                english_score = int(input("请输入修改后的英语成绩："))
                print("修改成功")
                room[name] = {"chinese": chinese_score, "math": math_score, "english": english_score}
            else :
                print("查询不到该学生信息")
        case "3":
            name = input("请输入要删除的学生的姓名：")
            if name in room:
                del room[name]
                print("删除成功")
            else :
                print("系统中不存在该学生")
        case "4":
             name = input("请输入要查询的学生的姓名：")
             if name in room:
                 print(f"学生{name}的成绩是：语文：{room[name]['chinese']}  数学：{room[name]['math']}  英语：{room[name]['english']}")
             else:
                 print("系统中不存在该学生")
        case "5":
            if not room:
                print("系统中没有学生，无法查看")
            else:
                for name, score in room.items():
                    print(f"学生{name}的成绩是：语文：{score['chinese']}  数学：{score['math']}  英语：{score['english']}")

        case "6":
            if not room:
                print("系统中没有学生，无法统计")
            else:
                num = 0
                chinese_total = 0
                math_total = 0
                english_total = 0

                chinese_min_list = []
                math_min_list = []
                english_min_list = []
                chinese_max_list = []
                math_max_list = []
                english_max_list = []

                chinese_min = room[list(room.keys())[0]]['chinese']#把set.key转化成list
                math_min = room[list(room.keys())[0]]['math']
                english_min = room[list(room.keys())[0]]['english']
                chinese_max = room[list(room.keys())[0]]['chinese']
                math_max = room[list(room.keys())[0]]['math']
                english_max = room[list(room.keys())[0]]['english']

                for name, score in room.items():
                    num += 1
                    chinese_total += score['chinese']
                    math_total += score['math']
                    english_total += score['english']

                    if score['chinese'] == chinese_max:
                        chinese_max_list.append(name)
                    elif score['chinese'] > chinese_max:
                        chinese_max_list.clear()
                        chinese_max_list.append(name)
                        chinese_max = score['chinese']

                    if score['chinese'] == chinese_min:
                        chinese_min_list.append(name)
                    elif score['chinese'] < chinese_min:
                        chinese_min_list.clear()
                        chinese_min_list.append(name)
                        chinese_min = score['chinese']

                    if score['math'] == math_max:
                        math_max_list.append(name)
                    elif score['math'] > math_max:
                        math_max_list.clear()
                        math_max_list.append(name)
                        math_max = score['math']

                    if score['math'] == math_min:
                        math_min_list.append(name)
                    elif score['math'] < math_min:
                        math_min_list.clear()
                        math_min_list.append(name)
                        math_min = score['math']

                    if score['english'] == english_max:
                        english_max_list.append(name)
                    elif score['english'] > english_max:
                        english_max_list.clear()
                        english_max_list.append(name)
                        english_max = score['english']

                    if score['english'] == english_min:
                        english_min_list.append(name)
                    elif score['english'] < english_min:
                        english_min_list.clear()
                        english_min_list.append(name)
                        english_min = score['english']
                print(f"语文的平均分是{chinese_total / num:.2f}")
                print(f"语文最高分的学生为：{','.join(chinese_max_list)}，他们的成绩是{chinese_max}分")
                print(f"语文最低分的学生为：{','.join(chinese_min_list)}，他们的成绩是{chinese_min}分")

                print(f"数学的平均分是{math_total / num:.2f}")
                print(f"数学最高分的学生为：{','.join(math_max_list)}，他们的成绩是{math_max}分")
                print(f"数学最低分的学生为：{','.join(math_min_list)}，他们的成绩是{math_min}分")

                print(f"英语的平均分是{english_total / num:.2f}")
                print(f"英语最高分的学生为：{','.join(english_max_list)}，他们的成绩是{english_max}分")
                print(f"英语最低分的学生为：{','.join(english_min_list)}，他们的成绩是{english_min}分")
#利用join将容器的元素（要是字符串）拼接，格式：'(拼接符)'.join(容器）
        case "7":
            print("您已成功退出系统，再见")
            break
        case _:
            print("操作错误，请重新输入")
            continue
