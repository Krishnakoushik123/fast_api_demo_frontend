from pydantic import BaseModel
class products(BaseModel):
    id:int
    core:str
    subcore:str
    combination:str
    role:str
    adv:str

'''def __init__(self,id:int,core:str,subcore:str,combination:str,role:str,adv:str):
        self.id=id
        self.core=core
        self.subcore=subcore
        self.combination=combination
        self.role=role
        self.adv=adv'''