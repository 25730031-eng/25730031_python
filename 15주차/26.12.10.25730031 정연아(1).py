class Counter:              #클래스 이름: counter
    def __init__(self):     #생성자
        self.count = 0      #counter -> 멤버 변수

    def increment(self):    #increment() -> 멤버 함수
        self.count += 1
a = Counter()               #Counter() 클랴스 -> a라는 실체를 만듬/ 먼저 실행 -> 초기화
a.increment()               #a객체를 이용해서 멤버 함수 increment 호출
a.increment()               #increment()가 추가 될 때마다 counter 숫자가 1개씩 올라감
print("카운터의값=", a.count)

print ("-"*30)


class Counter:
    def __init__(self, initValue = 0):
        self.count = initValue
    def increment(self):
        self.count += 1
a = Counter(30)
a.increment()
a.increment()
print("카운터의값=", a.count)

print("-"*30)

class Television:  #class이름: Television 
    def __init__(self, channel, volume, on): #생성자 (채널, 볼륨, TV상태)
        self.channel = channel
        self.volume = volume
        self.on = on
    def show(self): #멤버 함수 show() -> 현재 채널, 볼륨, TV상태 출력
        print(self.channel, self.volume, self.on)
    def setChannel(self, channel): #멤버 함수 setChannel() -> 체널을 전달 받아
        self.channel = channel #멤버 변수 channel에 저장 
    def getChannel(self): #멤버함수 setChannel() -> 멤버변수 channel 가져옴
        return self.channel

Tv1 = Television(11, 10, True)
s = Tv1  #참조 공유
Tv1.setChannel(20)
print(s.channel)
