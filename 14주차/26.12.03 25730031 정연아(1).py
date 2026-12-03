#Human 클래스 정의
class Human:
    pass

#class 생성자 (객체를 생성하면 자동으로 호출되는 함수)
#_init_

class Human:
    def __init__(self):
        print("생성자 호출")

#객체 만들기
areum = Human()
kim = Human()

#초기화할 때 제일 먼저 호출
class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

areum = Human("아름", 21)
print(areum.name, areum.age)
        
#class 함수 (who)
class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def who(self):
        print("이름: {} 나이: {}".format(self.name, self.age))

areum = Human("아름", 25)
areum.who() #객체.함수이름
