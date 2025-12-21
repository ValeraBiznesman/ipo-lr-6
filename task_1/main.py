# 1
list = ["dfrnhrt","lkmbf","qafk","lskma","jhaha","djnvcjs"] # создаю список из 6 строк
x=0
for a in range(len(list)): #для слов в списке
    if "a" in list[a]: # если в слове есть а
      x+=1
print(f"слов с буквой а: {x}")