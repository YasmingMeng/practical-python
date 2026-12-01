'''
Description: 
Date: 2026-11-27 18:14:26
LastEditTime: 2026-11-27 18:14:49
'''
from typing import TypedDict


class User(TypedDict):
    name: str
    age: int


user: User = {
    "name": "Tom",
    "age": "25"
}

print(user)