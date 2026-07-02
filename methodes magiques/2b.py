
"""class Timer:
    def _enter_(self):
        print("Debut du bloc")
        return self
    
    def _exit_(self, exc_type, exc_val, exc_tb):
        print("Fin du bloc")"""

class point:
  def _init_(self,x,y):
    self.x=x
    self.y=y

  def _str_ (self):
    return "point({x=self.x},{y=self.y})"
  def _add_ (self, p1,p2):
       self.p1=p1
       self.p2=p2
       return "add(p3=p1+p2)"
p1=(1,2)
p2=(3,4)

    
