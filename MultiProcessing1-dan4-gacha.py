import time
from multiprocessing import Process


# ##1-masala
# def sum_son(son):
#     time.sleep(2)  
#     result = sum(map(int, str(son)))
#     print(result)

# if __name__ == "__main__":
#     n = [23,32,43,435,33,432,2]
#     res = []
#     for i in n:
#         p = Process(target=sum_son,args=(i,))
#         p.start()
#         res.append(p)
    
#     for i in res:
#         i.join()


# ##2-masala
# def big_letter(letters):
#     res = []
#     for i in letters:
#         res.append(i.capitalize())

#     print(res)

# if __name__ == "__main__":
#     p = Process(target=big_letter,args=(["dfdf","dsdsdsd","wewewe","weddfefe","fdefef"],))

#     p.start()
#     p.join()

# ##3-masala
# def bigger_75(n):
#     res = []
#     for i in n:
#         if i>=75:
#             res.append(i)
#     print(res)
# if __name__ == "__main__":
#     p = Process(target=bigger_75,args=([564,546,45656,576,76,76,76,6,76,76,6,76,7,68,78],))
#     p.start()
#     p.join() 