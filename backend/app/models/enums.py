from enum import StrEnum

class Role(StrEnum):
    SUPER_ADMIN = "super_admin"
    VENDOR = "vendor"
    CUSTOMER = "customer"
