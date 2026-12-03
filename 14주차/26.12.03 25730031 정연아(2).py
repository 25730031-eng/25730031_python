#setter (설정) getter(가져오는거)
class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def who(self):
        print("이름:{} 나이:{}".format(self.name, self.age))

    def setlnfo(self, na, ag):
        self.name = na
        self.age = ag

han = Human("불명", "미상")
han.who()
han.setlnfo("한결", 42)
han.who()

#week14_p.16
class Counter:
    def __init__(self):
        self.counter = 0

    def increment(self):
        self.counter += 1

a = Counter() #0
a.increment() #1
a.increment() #2
a.increment() #3
print(a.counter)


#정보은닉이 없는 경우
class Student:
    def __init__(self):
        self.score = 80

s = Student()
s.score = -100
print(s.score)


#정보은닉을 적용한 경우
class Student:
    def __init__(self):
        self.__score = 80
#setter
    def set_score(self, score):
        if 0 <= score <= 100:
            self.__score = score
        else:
            print("잘못된 점수입니다")
    def get_score(self):
        return self.__score

s = Student()
s.set_score(-100)
print(s.get_score())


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

