class stack:
    def __init__(self):
        self.data=[]
    def insert(self,pos,values):
        self.data.insert(pos,values)
        print("value added:",values)
        print("stack:",self.data)
    def delete(self,pos):
        if self.data:
         if 0<=pos<len(self.data):
           removed=self.data.pop(pos)
           print("value removed:",removed)
           print("stack:",self.data)
         else:
           print("invalid position!")
        else:
           print("stack is empty:can not pop")
s=stack()
s.insert(0,10)
s.insert(1,20)
s.insert(2,30)

s.delete(1)