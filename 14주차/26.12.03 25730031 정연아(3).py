class Student:
    school = "한국고등학교"
    
    def __init__(self, name):
        self.name = name


s1 = Student("철수")
s2 = Student("영수")

print(s1.name)
print(s2.name)

print(s1.school)
print(s2.school)

#상속
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"{self.name}가 밥을 먹습니다.")

    def sleep(self):
        print(f"{self.name}가 잠을 잡니다.")

#자식
class Dog(Animal):
    def bark(self):
        print(f"{self.name}가 멍멍 짖습니다.")

class Cat(Animal):
    def meow(self):
        print(f"{self.name}가 멍멍 짖습니다.")

#객체 생
dog = Dog("홍순이")
cat = Cat("나비")

#부모 클래스에서 상속받은 메서드
dog.eat
dog.sleep()
#자식 클래스에서 상속받은 메서드
dog.bark()
#자식 클래스만의 매서드
cat.eat()
cat.meow()
