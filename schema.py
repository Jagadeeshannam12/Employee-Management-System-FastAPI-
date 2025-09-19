from pydantic import BaseModel
class CreateEmployee(BaseModel):
    name:str
    email:str
    department:str
    salary:int
class Employee(CreateEmployee):
    id:int
    class Config:
        orm_mode=True