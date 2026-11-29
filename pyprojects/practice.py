"""def getMaxNum(nums):
    max=nums[0]
    for num in nums[1:]:
        if num>max:
            max=num
    return max
print(getMaxNum([1,2,3,4,5,6,7,8]))

          
def secondLargest(nums):
   
   return sorted(set(nums))[-2]
print(secondLargest([4,6,5,9,0,8]))

odds = list(filter(lambda y: y% 2 != 0 , range(10)))
print(odds)
print([m for m in range(10) if m%2==0])
print({name:len(name) for name in ["kato","ouma"]})
pairs=[(x,y) for x in range(4) for y in range(2)]
print(pairs)

def count_up(start=0):
    while True:
        yield start
        start += 1

for n in count_up():
    if n > 5:
        break
    print(n)

def get_numbers():
    yield 1
    yield 2
    yield 3

gen = get_numbers()
print(next(gen))  # 1
print(next(gen))  # 2
print(next(gen))  # 3
try:
    print(next(gen))
except :
    print("next(gen) again raises StopIteration   ")   

import time
from functools import wraps

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} took {time.perf_counter() - start:.4f}s")
        return result
    return wrapper

@timer
def slow_sum(n):
    return sum(range(n))

slow_sum(5_000_000) 

from functools import wraps
from collections.abc import Iterator, Callable
from typing import Any

def log_calls(func: Callable[..., Any]) -> Callable[..., Any]:   # type hints + decorator
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"Calling {func.__name__}")
        return func(*args, **kwargs)
    return wrapper

@log_calls
def even_squares(limit: int) -> Iterator[int]:                    # generator
    for n in range(limit):
        if n % 2 == 0:
            yield n ** 2

result: list[int] = [x + 1 for x in even_squares(10)]             # comprehension
print(result)  # [1, 5, 17, 37, 65]




class GameCharacter:
    max_health=100
    max_mana=50
    def __init__(self,name,health,mana,level=0):
        self.name=name
        self.health=health
        self.mana=mana
        self.level=level
    
   

    @property
    def health(self):
        return self._health
    @health.setter
    def health(self,value):
        self._health=max(0,min(self.max_health,value))
       
    @property
    def mana(self):
        return self._mana
    @mana.setter
    def mana(self,value):
      
        self._mana=max(0,min(self.max_mana,value))
                              
     
    def  level_up(self):
        self.level+=1
        self.health=self.max_health
        self.mana=self.max_mana
        print(f"{self.name} leveled up to {self.level} !")

    def __str__(self):
        return ( f"Name:{self.name}\n"
                f" Level:{self.level}\n"
                f" Health:{self.health}\n"
                f" Mana:{self.mana}  \n"  
        )


hero=GameCharacter("Aria",104,-56)
print(hero)
hero.level_up()
print(hero)

import time
def fetch_sync(name,seconds):
    print(f"Start{name}")
    time.sleep(seconds)
    print(f"Done {name}")
fetch_sync("A",2)    
fetch_sync("B",6)
fetch_sync("c",6)


import asyncio
async def fetch(name,seconds):
           print(f"Start {name}")
           await asyncio.sleep(seconds)
           print(f"Done {name}")

async def main():
    await asyncio.gather(
        fetch("A",2),
        fetch("B",5),
        fetch("c",2)
    )    
asyncio.run(main())    


#asyncio




async def fetch_data(delay,id):# define  coroutine that simulates a time taking tasking
    print("fetching data.....id",id)
    await asyncio.sleep(delay)#simulates an I/O operation with a sleep
    print("data fetched",id)
    return {"data":"some data","id":id}
    #print("start of main routine")
async def main():# another async coroutine that calls the first riutine
     print("start of the main corotine ")
     task=fetch_data(2,1)
     task1=fetch_data(2,2)
     result =await task # await the fetch data coroute ,pase the execution of the main until fetch data completes
     print(f"Received result:{result}")
     result1=await task1
     print(f"received result:{result1}")
     print(f"End of main corotine")

asyncio.run(main())    

#tasks ->speeding up tasks
import asyncio

async def fetch_data(id,sleep_time):
    print(f"Corotine {id} starting to fetch data.")
    await asyncio.sleep(sleep_time)
    return {"id":id,"data":f"sample data from corotine {id}"}
async def main():#create tasks for running corotines cocurrently
    t1=asyncio.create_task(fetch_data("ID_1",2))
    t2=asyncio.create_task(fetch_data("ID_2",3))
    t3=asyncio.create_task(fetch_data("ID_3",1))

    re1=await t1
    re2=await t2
    re3=await t3

    print(re1,re2,re3)
asyncio.run(main())  
#gather func
import asyncio 

async def fetch_data(delay,id):# define  coroutine that simulates a time taking tasking
    print("fetching data.....id",id)
    await asyncio.sleep(delay)#simulates an I/O operation with a sleep
    print("data fetched",id)
    return {"data":"some data","id":id}
    #print("start of main routine")

async def main():
    results =await asyncio.gather (fetch_data(1,2) ,fetch_data(2,1) ,fetch_data(3,3))    

    for result in  results:
        print(f"received result:{result}")
asyncio.run(main()) """

import asyncio 

async def fetch_data(delay,id):# define  coroutine that simulates a time taking tasking
    print("fetching data.....id",id)
    await asyncio.sleep(delay)#simulates an I/O operation with a sleep
    print("data fetched",id)
    return {"data":"some data","id":id}
    #print("start of main routine")

async def main(): #task gruop
    tasks=[]
    async with asyncio.TaskGroup() as tg:
         for i,sleep_time in enumerate([2,1,3],start=1):
             task=tg.create_task(fetch_data(i,sleep_time))
             tasks.append(task)

             results = [task.result() for task in tasks]

             for result in results:
                 print(f"received result: {result}")
asyncio.run(main())                 
