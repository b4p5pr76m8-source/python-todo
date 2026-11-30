import json
tasks=[]
try:
    with open("tasks.json","r",encoding="utf-8") as file:
        tasks=json.load(file)
except FileNotFoundError:
    pass


while True:
    print("1. 追加  2. 一覧  3. 完了 4. 終了")
    number=int(input("番号を選んでください:"))
    
    if number ==1:
        task=input("タスクを入力してください:")
        new_task = {"title":task, "done":False}
        tasks.append(new_task)
    elif number==2:
        for index, item in enumerate(tasks, start=1):
            if item["done"]==True:
                print(f"{index} [済]{item['title']}")
            else:
                print(f"{index} [未]{item['title']}")
             



        
    elif number==3:
        number1=int(input("何番のタスクを完了にしますか？"))
        if  number1 >=1 and len(tasks)>=number1:
            selected_task = tasks[number1 - 1]
            selected_task["done"]=True
            
        else:
            print("その番号のタスクはありません")
    elif number==4:
        with open("tasks.json","w",encoding="utf-8") as file:
            json.dump(tasks, file, ensure_ascii=False, indent=2)
        break


