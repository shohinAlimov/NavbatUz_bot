from enum import Enum

class Commands(str, Enum):
    START = "start"
    CANCEL = "cancel"
    FILE = "file"
    PRODUCT = "product"
    REG = "reg"
    USERS = "users"
