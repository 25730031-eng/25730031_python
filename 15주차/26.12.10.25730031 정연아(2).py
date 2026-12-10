class Person(): #person 클래스
    def __init__(self, name): #생성자 이름을 초기화
        self.name = name
    def getName(self): #멤버 변수 name 가져오는 멤버함수(getName())
        return self.name
    def isStudent(self): #isStudent 멤버 함수
        return False
class Student(Person): #Student 자식 클래스, person 부모 클래스
    #상속 특징 -> 자식가 부모클래스에 모든 멤버를 사용, 반대는 안돼.
    def __init__(self, name, gpa):
        super().__init__(name) #super() 부모클래스에 있는 생성자 호출
        self.gpa= gpa
    def isStudent(self): #isStudent() 멤버 함수 true 반환
        return True
obj1 = Person("Kim")  
print(obj1.getName(), obj1.isStudent())
obj2 = Student("Park", 4.3) 
print(obj2.getName(), obj2.isStudent())
