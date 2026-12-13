# Python프로그래밍 전체 강의 핵심 정리 (`python_notes.md`)

> **강의 기준**: Python프로그래밍 (112773, 배한별 교수) Lecture 01 ~ Lecture 13 (보충 슬라이드 및 실습 파일 `fibo.py`·`dummy.txt`·`input.txt`·`proverbs.txt`·`sales.txt`·`summary.txt`) + **프로그래밍 언어 실습 과제 25편(이진관 교수, Turtle·Pillow·Pygame·tkinter GUI 통합본)**  
> **표기 안내**: `[강의 강조]`는 슬라이드·보충 도표 핵심 포인트, `[함정 주의]`는 시험 단골 오답 포인트입니다.

---

## Lecture 1. 파이썬 기초 문법과 데이터형

### 1.1 변수, `print()` 서식, `input()`, 연산자
- **변수 선언과 `type()`**: 별도 자료형 키워드 없이 대입문(`=`)으로 변수 생성. 기본 자료형은 `bool`, `int`, `float`, `str`이며 `type(변수)`로 확인한다.
- **`print()` 서식 문자 (표 2-1)**:
  | 서식 | 설명 | 예시 |
  | :--- | :--- | :--- |
  | `%d`, `%x`, `%o` | 정수 (10진수, 16진수, 8진수) | `print("%d" % 100)` → `100` |
  | `%f` | 실수 (소수점이 붙은 수) | `0.5`, `3.14`, `3.14e3` |
  | `%c` | 문자 하나로 된 글자 | `'b'`, `'한'` |
  | `%s` | 한 글자 이상의 문자열 | `"안녕"`, `"abcdefg"` |
  - `[함정 주의]` 서식 개수와 값 개수가 다르면 `TypeError` 발생! 여러 값을 출력할 때는 괄호와 쉼표로 묶는다: `print("%d %d" % (100, 200))`.
  - `print("100+100")`은 문자열 `"100+100"` 그대로 출력하지만 `print("%d" % (100+100))`은 연산 결과 `200`을 출력한다.
- **`input()` 입력과 형변환**: `input("설명")`은 키보드 입력을 **항상 문자열(`str`)**로 반환한다. 숫자 계산에는 반드시 `int()` 또는 `float()`로 변환한다.
- **산술·대입·관계 연산자**:
  - `a / b`: 실수 나눗셈 (`5 / 3` → `1.6666666666666667`)
  - `a // b`: 정수 몫 (`5 // 3` → `1`) / `a % b`: 나머지 (`5 % 3` → `2`) / `a ** b`: 거듭제곱 (`5 ** 3` → `125`)
  - 복합 대입 연산자: `+=`, `-=`, `*=`, `/=`, `//=`, `%=`, `**=`
  - 관계 연산자: `==`, `!=`, `>`, `<`, `>=`, `<=` (결과는 `True`/`False`)

### 1.2 조건문·반복문·함수와 스코프
- **조건문 / 반복문**:
  - `if 조건:` / `else:` 구조. 들여쓰기(indentation)로 블록을 구분한다.
  - `for i in range(시작값, 끝값+1, 증가값):` — 예: `range(0, 3, 1)`은 `[0, 1, 2]`와 동일하게 0, 1, 2를 순회한다.
  - `while True:` 무한 루프 중단 키는 `Ctrl + C`.
  - `break`는 가장 안쪽 반복문을 즉시 탈출하고, `continue`는 현재 회차의 남은 문장을 건너뛰고 다음 반복으로 이동한다.
- **지역변수 vs 전역변수 & `global` 예약어** `[강의 강조]`:
  ```python
  def func1():
      global a   # 이 함수 안에서 a는 전역 변수
      a = 10
      print("func1()에서 a 값 %d" % a)

  def func2():
      print("func2()에서 a 값 %d" % a)

  a = 20         # 전역 변수
  func1()        # func1()에서 a 값 10
  func2()        # func2()에서 a 값 10
  ```
  - `[함정 주의]` 함수 안에서 `global` 없이 `a = 10`을 대입하면 전역변수와 이름만 같은 **별도의 지역변수**가 생성되어 전역변수 값은 변하지 않는다.
- **반환값이 여러 개인 함수**: 리스트(`return retList`)나 튜플로 여러 결과를 묶어 반환할 수 있다 (`hap, sub = myList[0], myList[1]`).

### 1.3 파이썬 데이터형 분류 (가변형 vs 불변형)
| 대분류 | 세부 분류 | 자료형 | 특징 |
| :--- | :--- | :--- | :--- |
| **기본 데이터형** | 리터럴·불·숫자형 | `bool`, `int`, `float` | 상수·참/거짓·정수·실수 |
| **연속형 (가변형)** | 변경 가능(Mutable) | `list`, `dict`, `set` | 원소 추가·수정·삭제 가능 |
| **연속형 (불변형)** | 변경 불가(Immutable) | `str`, `tuple` | 생성 후 내부 원소 직접 수정 불가 |

- **리스트 (`list`)**:
  - 음수 인덱스: `aa[-1]`은 맨 마지막 원소. 슬라이싱: `aa[시작:끝+1]` (시작 또는 끝 생략 가능).
  - 주요 조작 함수 (표 2-5): `append(값)`, `pop()`, `sort()`, `reverse()`, `index(값)`, `insert(위치, 값)`, `remove(값)`(첫 번째 일치 항목만 삭제), `extend(리스트)`, `count(값)`, `clear()`, `del(리스트[위치])`, `len(리스트)`, `copy()`, `sorted(리스트)`(원본 유지·새 리스트 반환).
  - **리스트 컴프리헨션 (함축)** `[강의 강조]`:
    ```python
    numList = [num * num for num in range(1, 6)]              # [1, 4, 9, 16, 25]
    numList = [num for num in range(1, 21) if num % 3 == 0]   # [3, 6, 9, 12, 15, 18]
    list2 = [[0 for _ in range(4)] for _ in range(3)]         # 3행 4열 0 채우기
    ```
- **딕셔너리 (`dict`)**:
  - `{키: 값}` 쌍으로 구성. 키는 유일해야 하며 동일 키가 중복되면 **마지막 키의 값**이 적용된다.
  - `[함정 주의]` `d[없는키]`는 `KeyError` 오류를 발생시키지만, `d.get(없는키)`는 오류 없이 `None`을 반환한다!
  - 조회 메소드: `keys()`, `values()`, `items()` (튜플 쌍), 멤버십 검사: `키 in 딕셔너리` (`True`/`False`).
- **세트 (`set`)**:
  - 중복 없는 유일한 값만 저장 (`{1, 2, 3}`, 중복 원소 자동 제거). 리스트의 고유 종류 파악 시 `set(리스트)` 활용.
  - 집합 연산: 교집합 `&` (`intersection`), 합집합 `|` (`union`), 차집합 `-` (`difference`), 대칭 차집합 `^` (`symmetric_difference`).
- **문자열 (`str`)**:
  - 불변형. 연결 `+`, 반복 `*`, 길이 `len()`.
  - 검색: `count()`, `find()`(왼쪽부터, 없으면 `-1`), `rfind()`(오른쪽부터), `index()`(없으면 `ValueError` 오류 발생!).
  - 분리·결합·매핑: `split()`(리스트 반환), `구분자.join(리스트)`, `list(map(int, ['2022', '12', '31']))` → `[2022, 12, 31]`.
- **튜플 (`tuple`)**:
  - 소괄호 `()` (생략 가능: `tt2 = 10, 20, 30`). 읽기 전용이므로 항목 수정(`tt[0] = 1`) 시 `TypeError` 발생 (`del(tt)`로 튜플 자체 삭제는 가능).
  - `[함정 주의]` 원소가 1개인 튜플은 반드시 뒤에 쉼표(`,`)를 붙여야 한다! `(10)`은 정수 `int`, `(10,)` 또는 `10,`이 튜플이다.

---

## Lecture 2. 객체지향 프로그래밍(OOP) 기초와 클래스·생성자

### 2.1 절차지향 vs 객체지향, 객체·클래스·캡슐화
- **절차지향(Procedural)**: 프로시저(함수)의 순차적 실행 중심.
- **객체지향(OOP)**: 서로 관련된 **데이터(속성, attribute/변수)**와 **함수(동작, action/메소드)**를 하나의 덩어리인 **객체(object)**로 묶어 프로그램을 구성.
- **클래스(class)와 인스턴스(instance)**: 클래스는 객체를 찍어내는 설계도(청사진·형틀), 클래스로부터 생성된 실제 객체를 인스턴스라 한다.
- **파이썬의 모든 것은 객체**: 정수·문자열·리스트 모두 객체이므로 `"Everything in Python is an object".upper()`처럼 바로 메소드를 호출할 수 있다.
- **캡슐화(Encapsulation)**: 공용 인터페이스만 외부에 제공하고 내부 구현 세부사항을 감추는 기법.

### 2.2 클래스 정의, 생성자 `__init__`, 매개변수 규칙
```python
class Counter:
    def __init__(self, initValue=0):  # 생성자 + 디폴트 매개변수
        self.count = initValue        # 인스턴스 변수 생성 및 초기화
    def increment(self):
        self.count += 1

a = Counter(100)  # self.count = 100
b = Counter()     # self.count = 0 (디폴트 매개변수 적용)
```
- **디폴트 매개변수(Default Parameter)**: `def greet(name, msg="별일 없죠?"):`처럼 기본값을 지정해 인수 생략 시 자동 대입.
- **위치 인수 vs 키워드 인수** `[함정 주의]`:
  - `sub(10, 20, 30)` (위치), `sub(x=10, y=20, z=30)` (키워드), `sub(10, y=20, z=30)` (혼합 가능).
  - **`sub(x=10, 20, 30)`은 `SyntaxError: positional argument follows keyword argument` 오류 발생!** 키워드 인수 뒤에 위치 인수가 올 수 없다.
- **Lab: `Television` 클래스**: 인스턴스 변수 `channel`, `volume`, `on` 및 메소드 `show()`, `setChannel(channel)`, `getChannel()` 정의.

---

## Lecture 3. 정보 은닉, 객체 참조, 클래스 변수

### 3.1 정보 은닉(Private 변수)과 접근자·설정자
- **Private 인스턴스 변수**: 변수 이름 앞에 언더스코어 2개(`__`)를 붙인다 (`self.__name`, `self.__age`, `self.__balance`).
- 외부에서 `obj.__age`로 직접 접근하면 `AttributeError: 'Student' object has no attribute '__age'` 오류가 발생한다.
- `[함정 주의]` 파이썬은 내부적으로 네임 맹글링(Name Mangling)을 수행하므로 `obj._Student__age` 형태로는 접근이 가능하다.
- **접근자(Getter) & 설정자(Setter)**:
  - Getter(`getName()`, `getAge()`): private 인스턴스 변수 값을 반환.
  - Setter(`setName(name)`, `setAge(age)`): private 인스턴스 변수 값을 검증/설정.
- **Lab: `BankAccount` 클래스**: `self.__balance = 0`으로 잔액을 은닉하고 `deposit(amount)`와 `withdraw(amount)`로만 입출금 처리.

### 3.2 객체 참조, `is`/`is not`, `None`, 함수 전달
- **객체 참조와 공유**: 파이썬 변수는 객체 자체가 아니라 객체의 **메모리 주소(참조값)**를 저장한다.
  ```python
  t = Television(11, 10, True)
  s = t          # 참조 복사(공유): s와 t가 같은 객체를 가리킴
  s.channel = 9  # t.channel도 9로 변경됨!
  ```
- **동일 객체 검사**: `s is t` (같은 메모리 객체를 참조하면 `True`), `s is not t` (다른 객체면 `True`).
- **`None` 참조값**: 아무 객체도 가리키지 않음을 표현. `if myTV is None:` 형태로 비교.
- **객체를 함수로 전달할 때** `[강의 강조]`: 객체의 참조가 전달되므로 함수 내부에서 `t.volume = 2`처럼 속성을 변경하면 호출 측 원본 객체(`myTV`)의 속성도 함께 변경된다!

### 3.3 클래스 변수 vs 인스턴스 변수
```python
class Television:
    serialNumber = 0  # 클래스 변수: 모든 객체가 단 하나를 공유

    def __init__(self, channel, volume, on):
        self.channel = channel
        self.volume = volume
        self.on = on
        Television.serialNumber += 1
        self.number = Television.serialNumber  # 각 객체 고유 인스턴스 변수
```
- **클래스 변수(Class Member)**: 클래스 정의 내부, 메소드 바깥에 선언. 모든 인스턴스가 하나의 값을 공유하며 `클래스명.변수명`으로 접근한다 (`Monster.NORMAL`, `Dog.kind = "Bulldog"` 등 상수·공통 속성 정의에 적합).
- **인스턴스 변수**: `self.변수명`으로 생성되며 각 객체마다 독립된 저장 공간을 갖는다.

---

## Lecture 4 & Lecture 10(후반). 특수 메소드와 연산자 오버로딩

### 4.1 특수 메소드(Special Method)와 연산자 오버로딩
- **연산자 오버로딩(Operator Overloading)**: 객체에 `+`, `-`, `*`, `<`, `==` 등의 연산자를 적용할 때 미리 약속된 특수 메소드(`__add__`, `__lt__` 등)가 자동으로 호출되도록 정의하는 기능.
- **주요 연산자-특수 메소드 매핑표** `[강의 강조]`:
  | 연산자 | 특수 메소드 | 설명 | 연산자 | 특수 메소드 | 설명 |
  | :--- | :--- | :--- | :--- | :--- | :--- |
  | `x + y` | `__add__(self, y)` | 덧셈 | `x < y` | `__lt__(self, y)` | 작음 |
  | `x - y` | `__sub__(self, y)` | 뺄셈 | `x <= y` | `__le__(self, y)` | 작거나 같음 |
  | `x * y` | `__mul__(self, y)` | 곱셈 | `x == y` | `__eq__(self, y)` | 같음 |
  | `x / y` | `__truediv__(self, y)` | 실수 나눗셈 | `x != y` | `__ne__(self, y)` | 같지 않음 |
  | `x // y` | `__floordiv__(self, y)` | 정수 나눗셈 | `x > y` | `__gt__(self, y)` | 큼 |
  | `x % y` | `__mod__(self, y)` | 나머지 | `x >= y` | `__ge__(self, y)` | 크거나 같음 |
  | `x ** y` | `__pow__(self, y)` | 지수 | `divmod(x,y)` | `__divmod__(self, y)` | 몫과 나머지 |
  | `x << y` | `__lshift__(self, y)` | 왼쪽 비트 이동 | `x >> y` | `__rshift__(self, y)` | 오른쪽 비트 이동 |
  - `[함정 주의]` Lecture 4 표에 `!=`가 `__neq__`로 표기되어 있으나 실제 Python 3 표준 특수 메소드 이름은 Lecture 10 표의 **`__ne__`**이다! 또한 사용자 정의 클래스에 `__add__`를 정의하지 않고 `p1 + p2`를 실행하면 `TypeError: unsupported operand type(s) for +`가 발생한다.
- **오버라이딩 vs 연산자 오버로딩 비교 (Lecture 10 보충)** `[강의 강조]`:
  | 구분 | 메소드 오버라이딩 (Overriding) | 연산자 오버로딩 (Operator Overloading) |
  | :--- | :--- | :--- |
  | **의미** | 상속받은 메소드를 자식 클래스에서 재정의 | 연산자가 자료형에 따라 다르게 동작하도록 정의 |
  | **대상** | 상속받은 메소드 | `+`, `-`, `==`, `<` 등의 연산자 |
  | **구현** | 일반 메소드 또는 특수 메소드 재정의 | `__add__`, `__sub__`, `__eq__` 등 특수 메소드 정의 |
  | **상속 필요 여부** | **필요함** | **필요 없음** |
- **대표 Lab 구현**:
  - **`Vector2D` Lab**: `__add__`, `__sub__`는 새 `Vector2D` 객체 반환, `__eq__`는 `self.x == other.x and self.y == other.y`, `__str__`는 `'(%g, %g)' % (self.x, self.y)`.
  - **`Line` 객체 Lab**: 생성자 `__init__`, 소멸자 `__del__`(`del(line)` 시 자동 호출), `__add__`(길이 합 반환), `__lt__`, `__eq__`.

---

## Lecture 5 & Lecture 6. 파일 입출력과 예외 처리

### 5.1 파일 열기·모드 6종·`with` 문
- **기본 형식**: `f = open("파일이름", "모드")` ... `f.close()`, 또는 자동 닫기를 보장하는 **`with open("dummy.txt", "r") as f:`** 권장.
- **파일 모드 6종 핵심 비교 (Lecture 5 보충 표)** `[강의 강조]`:
  | 모드 | 읽기 | 쓰기 | 기존 내용 | 열었을 때 커서 위치 | `seek()` 후 쓰기 | 파일 없을 때 |
  | :--- | :---: | :---: | :--- | :--- | :--- | :--- |
  | `r` | O | X | 유지 | 처음 | 쓰기 불가 | **오류 (`FileNotFoundError`/`IOError`)** |
  | `r+` | O | O | 유지 | 처음 | 이동한 위치부터 덮어쓰기 | **오류** |
  | `w` | X | O | **모두 삭제** | 처음 | 이동한 위치부터 쓰기 | 새로 생성 |
  | `w+` | O | O | **모두 삭제** | 처음 | 이동한 위치부터 쓰기 | 새로 생성 |
  | `a` | X | O | 유지 | **끝** | **위치를 옮겨도 쓰기는 항상 끝!** | 새로 생성 |
  | `a+` | O | O | 유지 | **끝** | **위치를 옮겨도 쓰기는 항상 끝!** | 새로 생성 |
  - `[함정 주의]` `a`와 `a+` 모드는 `seek()`로 파일 포인터를 앞으로 옮겨도 쓰기 연산은 **항상 파일 맨 끝**에만 추가된다! 반면 `r`/`r+`는 파일이 존재하지 않으면 오류가 발생하며, `w`/`w+`는 기존 파일 내용을 모두 삭제한다.

### 5.2 파일 읽기 3대 메소드 & 텍스트 처리 (`dummy.txt`, `sales.txt`, `proverbs.txt`)
- **`read()` vs `readline()` vs `readlines()` 비교 (`dummy.txt` 기준)** `[강의 강조]`:
  | 메소드 | 반환 자료형 | 동작 방식 및 함정 |
  | :--- | :--- | :--- |
  | `f.read()` | `str` (문자열 1개) | 파일 전체 전문을 개행 문자(`\n`) 포함 단일 문자열로 반환 (`f.read(1)`은 1문자씩 읽기) |
  | `f.readline()` | `str` (한 줄) | 개행 문자 `\n`을 포함한 한 줄 반환. 더 이상 읽을 줄이 없으면 빈 문자열 `""` 반환 |
  | `f.readlines()` | `list[str]` | 모든 줄을 `\n`이 붙은 문자열 원소들로 묶어 리스트로 반환 |
  - `[함정 주의]` 파일 객체는 현재 읽은 위치(포인터)를 기억하므로 `read()`나 `readlines()`로 끝까지 읽은 뒤 다시 `readline()`을 호출하면 `""`이 반환된다.
  - `readline()`이 반환한 문자열 끝에는 `\n`이 남아 있어 `print(line)`만 하면 빈 줄이 하나 더 출력된다 → **`line.rstrip()`**으로 우측 개행/공백 제거!
- **문자열 공백/문자 제거 & 단어 분리**:
  - `s.strip()` / `s.strip('#')` (양쪽 제거), `s.lstrip('#')` (왼쪽), `s.rstrip('#')` (오른쪽).
  - `proverbs.txt` 단어 분리: `for line in infile:` → `line.rstrip()` → `line.split()`(공백 기준 단어 리스트 반환).
- **Lab: 매출 파일 처리 (`sales.txt` → `summary.txt`)**:
  - `sales.txt`의 5개 매출(`1000000`, `1000000`, `1000000`, `500000`, `1500000`)을 `int(line)`으로 누적해 총매출 `5000000`, 평균 일매출 `1000000.0`을 `summary.txt`에 `write()`로 기록 (`write()`에는 반드시 `str()` 변환 필요).
- **문자 인코딩**: 전 세계 문자를 표현하는 유니코드 중 **UTF-8**(1~4바이트 가변 길이)을 가장 많이 사용: `open("input.txt", "r", encoding="utf-8")`.

### 5.3 예외 처리 (`try` - `except` - `else` - `finally`)
- **예외 처리 목적**: 오류 발생 시 사용자에게 알리고 데이터를 저장한 뒤 프로그램이 우아하게(gracefully) 종료되도록 함.
- **주요 내장 예외 유형**:
  - `ZeroDivisionError`: 0으로 나눌 때 (`2 / 0`)
  - `IOError` (`OSError`/`FileNotFoundError`): 파일을 열거나 쓸 수 없을 때
  - `ImportError`: 모듈을 찾을 수 없을 때
  - `ValueError`: 연산·내장함수 인수의 값이 부적절할 때 (`int("23.5")`)
  - `KeyboardInterrupt`: 사용자가 인터럽트 키(`Ctrl+C` 등)를 눌렀을 때
  - `EOFError`: 파일 끝(EOF)에 도달했는데 계속 읽으려 할 때
- **4가지 예외 처리 구조 실행 흐름** `[강의 강조]`:
  ```python
  try:
      fh = open("testfile", "w")
      fh.write("테스트 데이터를 파일에 씁니다!!")
  except IOError as e:
      print("Error:", e)        # 예외 발생 시 첫 번째 일치하는 except 실행
  else:
      print("정상 기록 완료")   # try에서 예외가 발생하지 않았을 때만 실행
  finally:
      fh.close()                # 예외 발생 여부와 무관하게 무조건 마지막에 실행
  ```
  - `[함정 주의]` `else` 블록은 예외가 **없을 때만** 실행되고, `finally` 블록은 예외 발생 **여부와 상관없이 항상** 실행된다!

---

## Lecture 7-1 & Lecture 7-2. 상속, 다형성, 다중 상속(MRO), `object` 클래스

### 7.1 상속(`is-a`), `super()`, `isinstance()`, private 멤버
- **상속 문법**: `class 자식클래스(부모클래스):` (자식=서브 클래스, 부모=슈퍼 클래스). 클래스 다이어그램 화살표는 **자식 → 부모** 방향으로 그린다.
- **부모 생성자 호출 필수 (`super().__init__()`)** `[함정 주의]`:
  - 자식 클래스에서 `__init__()`을 새로 정의할 때 `super().__init__(...)` (또는 `부모클래스.__init__(self, ...)`)을 호출하지 않으면 부모의 인스턴스 변수가 생성되지 않는다!
  - `Animal`/`Dog` 예제: `Dog.__init__`에서 `super().__init__`을 생략하면 `d.name`과 `d.eat()`은 정상이지만 `d.age` 접근 시 **`AttributeError`** 발생!
- **`type()` vs `isinstance()`**:
  - `y = Dog()`일 때 `type(y)`는 `<class '__main__.Dog'>`이지만, `isinstance(y, Animal)`은 상속 관계까지 인정해 **`True`**를 반환한다!
- **부모의 private 멤버 (`__money`)**: 자식 클래스에서 `super().__init__()`을 호출해도 `obj.money`나 `obj.__money`로는 접근 불가(`AttributeError`).

### 7.2 다형성(Polymorphism)과 메소드 오버라이딩
- **다형성**: 하나의 식별자(메소드명·내장함수 `len()`)로 여러 타입의 객체를 일관되게 처리하는 기법 (`Shape`의 `draw()`, `getArea()`를 `Circle`·`Rectangle` 리스트에서 동일하게 호출).
- **메소드 오버라이딩**: 자식 클래스에서 부모 메소드를 재정의. 필요 시 `super().draw()`로 부모의 원래 메소드도 함께 호출 가능 (`Manager.getSalary()`에서 `super().getSalary() + self.bonus`).
- **추상 메소드 흉내**: 부모 `Shape.getArea()` 본문에 `raise NotImplementedError("이것은 추상메소드입니다.")`를 넣어 자식 클래스가 반드시 오버라이딩하도록 강제.
- **대표 Lab**: `Bank` → `BadBank`(10.0) / `NormalBank`(5.0) / `GoodBank`(3.0), `Employee` → `Manager`, `BankAccount` → `SavingsAccount`(이자 추가) / `CheckingAccount`(수표 발행 수수료 `10000`원 합산 인출).

### 7.3 다중 상속, 다이아몬드 문제, MRO (`mro()`)
- **다중 상속 문법**: `class CollegeStudent(Person, Student):`
- **다이아몬드 문제**: `D(B, C)`에서 `B`와 `C`가 공통 부모 `A`를 상속받을 때 어떤 `greet()`을 호출해야 하는지 모호해지는 문제. 파이썬은 **MRO(Method Resolution Order)**로 해결한다.
- **`C.mro()`와 `super()` 연쇄 실행 순서 (Lecture 7-2 보충)** `[강의 강조]`:
  ```python
  class A:
      def __init__(self):
          print("A 시작"); print("A 끝"); super().__init__()
  class B:
      def __init__(self):
          print("B 시작"); print("B 끝")
  class C(A, B):
      def __init__(self):
          print("C 시작"); super().__init__(); print("C 끝")
  ```
  - `C.mro()` 결과: `[C, A, B, object]` (왼쪽 부모 `A` 우선 탐색!).
  - `C()` 실행 출력 순서: `C 시작` → `A 시작` → `A 끝` → `B 시작` → `B 끝` → `C 끝` (`A` 내부의 `super()`가 MRO 다음 순서인 **`B`**를 호출함!).
- **다중 상속 생성자 호출 2가지 방식**:
  1. 명시적 호출: `A.__init__(self, name); B.__init__(self, year)`
  2. `super()` 지정 호출: `super().__init__(name); super(A, self).__init__(year)`

### 7.4 `object` 클래스와 `__str__` vs `__repr__`, `is-a` vs `has-a`
- 모든 파이썬 클래스의 최상위 조상은 **`object`** 클래스이다.
- **`object` 클래스의 특수 메소드 존재 여부 (Lecture 7-2 보충)** `[강의 강조]`:
  - **`object`에 기본 존재 (O)**: `__init__()`, `__str__()`, `__repr__()`, `__eq__()` (기본 동일성 비교).
  - **`object`에 존재하지 않음 (X)**: `__add__()`, `__sub__()`, `__mul__()`, `__del__()` (직접 구현 필요).
- **`print(obj)` vs `repr(obj)` 호출 규칙 4가지** `[함정 주의]`:
  | 재정의 여부 | `print(obj)` (`str(obj)`) | `repr(obj)` |
  | :--- | :--- | :--- |
  | 둘 다 없음 | 기본 객체 표현 (`<... object at ...>`) | 기본 객체 표현 |
  | `__str__()`만 있음 | **`__str__()` 사용** | 기본 `__repr__()` 사용 |
  | `__repr__()`만 있음 | **`__repr__()`의 표현 사용** (`object.__str__`가 `repr(self)` 호출!) | **`__repr__()` 사용** |
  | 둘 다 있음 | **`__str__()` 사용** | **`__repr__()` 사용** |
- **클래스 간 관계**:
  - **`is-a` 관계 (상속)**: `Car is a Vehicle`, `Dog is an Animal`, `Circle is a Shape`.
  - **`has-a` 관계 (구성, Composition)**: 한 클래스가 다른 객체를 속성으로 보유 (`Library has a Book`, `MyCar has an Engine`, `person1.pet = dog1`).

---

## Lecture 8(추가포함) & Lecture 9. 내장 함수, 정렬, 람다식과 함수형 프로그래밍

### 8.1 핵심 내장 함수 14종
| 함수 | 기능 및 대표 예시 | 함정 / 포인트 |
| :--- | :--- | :--- |
| `abs(x)` | 절댓값 (`abs(-30.92)` → `30.92`) | 정수·실수 모두 지원 |
| `all(seq)` | 시퀀스 **모든** 항목이 참이면 `True` | `0`, `False`가 하나라도 있으면 `False` |
| `any(seq)` | 시퀀스 항목 중 **하나라도** 참이면 `True` | `[0, False]` → `False`, `[0, 1]` → `True` |
| `eval(expr)` | 문자열 수식을 파싱·실행 (`eval('2**10')` → `1024`) | 외부 입력 직접 실행은 보안 주의 |
| `sum(seq, start=0)` | 시퀀스 합계 (`sum([1, 2, 3], 20)` → `26`) | 두 번째 인수는 초기 누적값! |
| `len(obj)` | 문자열·리스트·딕셔너리 등 길이 반환 | 다형성 대표 사례 |
| `list(iterable)` | 문자열·튜플·이터레이터를 리스트로 변환 | `map`/`filter`/`zip`/`enumerate` 출력 시 필수 |
| `map(func, iter)` | 각 원소에 함수 적용한 이터레이터 반환 | `list(map(square, mylist))` |
| `filter(func, iter)` | 함수가 `True`를 반환하는 원소만 추출 | `list(filter(lambda x: x > 3, seq))` |
| `dir(obj)` | 객체가 가진 모든 변수·메소드 이름 리스트 반환 | 객체 탐색 도구 |
| `max()` / `min()` | 최댓값 / 최솟값 반환 | 리스트·튜플·문자열 지원 |
| `enumerate(seq, start=0)` | `(인덱스, 값)` 튜플 생성 | `start=1` 지정 시 1번부터 시작! |
| `zip(s1, s2)` | 두 시퀀스를 같은 인덱스끼리 튜플로 묶음 | `[(1, 'one'), (2, 'two'), ...]` |

### 8.2 정렬(`sort()` vs `sorted()`)과 `key` 매개변수
- **`list.sort()` vs `sorted(iterable)`** `[함정 주의]`:
  - `myList.sort()`: 리스트 전용 메소드, **원본 리스트 자체를 변경**하고 `None` 반환.
  - `sorted(iterable)`: 모든 반복 가능 객체에 사용 가능, **원본은 유지**하고 정렬된 새 리스트 반환! (Lecture 9 예제에서 `sorted(data, ...)` 결과를 대입하지 않고 `print(data)` 하면 원래 순서가 그대로 출력됨!)
- **`key` 매개변수와 `reverse=True`**:
  - 대소문자 무시 단어 정렬: `sorted(text.split(), key=str.lower)`
  - 튜플/객체 특정 필드 정렬: `sorted(students, key=lambda s: s[2])` 또는 `sorted(students, key=lambda s: s.number, reverse=True)` (내림차순).
  - 일반 함수도 `key=keyAge`처럼 **함수 이름만(괄호 없이!)** 전달한다.

### 8.3 람다식(`lambda`)과 `map`·`filter`·`reduce`
- **람다식(Lambda)**: 이름이 없고 몸체(단일 표현식)만 있는 익명 함수 (`lambda 매개변수: 반환식`). 1회성 콜백·정렬 키 등에 사용.
- **`functools.reduce(func, seq)`** `[강의 강조]`:
  - `import functools` 필요! 시퀀스 원소에 2인수 함수를 왼쪽부터 누적 적용해 **단일 값** 반환 (`functools.reduce(lambda x, y: x + y, [1, 2, 3, 4])` → `10`).
- **Lecture 9 대표 Lab**:
  - 화씨→섭씨 변환: `list(map(lambda x: (5.0/9.0)*(x-32.0), f_temp))`
  - 주문 금액 계산 (`orders = [["1", "재킷", 5, 120000], ...]`): `list(map(lambda x: (x[0], x[2] * x[3]), orders))` → `[('1', 600000), ...]`.

---

## Lecture 10(전반) & Lecture 10-2(보완). 이터레이터, 제너레이터, 모듈

### 9.1 이터레이터(Iterator)와 제너레이터(Generator)
- **이터레이터 구현 프로토콜** `[강의 강조]`:
  1. `__iter__(self)`: 이터레이터 객체 자신(`return self`)을 반환.
  2. `__next__(self)`: 다음 값을 반환하며, 더 이상 반환할 값이 없으면 **`raise StopIteration`** 예외를 발생시켜 `for` 루프를 종료한다.
- **대표 예제**: `MyCounter(low, high)` 및 `FibIterator(a=1, b=0, maxValue=50)` → `1 1 2 3 5 8 13 21 34`.
- **제너레이터(Generator)**: 함수 내부에 `return` 대신 **`yield`** 키워드를 사용해 간편하게 이터레이터를 생성한다 (`def myGenerator(): yield 'first'; yield 'second'; yield 'third'`).

### 9.2 모듈 작성·임포트·`__name__ == "__main__"`·`sys.argv` (`fibo.py`)
- **모듈(Module)**: 함수·변수·클래스를 모아 놓은 `.py` 파일. 유지보수와 코드 재사용성 향상.
- **임포트 4가지 방식**:
  - `import fibo` → `fibo.fib(1000)` (`fibo.__name__`은 `'fibo'`)
  - `from fibo import fib` → 모듈명 없이 `fib(1000)` 직접 호출
  - `from fibo import *` → 모든 항목 임포트
  - `import numpy as np` → 모듈 별칭(alias) 지정
- **`if __name__ == "__main__":` 동작 원리 (Lecture 10-2 보충)** `[강의 강조]`:
  - **`python fibo.py 50`으로 직접 실행 시**: `__name__`이 `"__main__"`이므로 `if` 블록 내부가 **실행됨**.
  - **다른 파일에서 `import fibo`로 불러올 시**: `__name__`이 모듈명 `"fibo"`이므로 `if` 블록 내부는 **실행되지 않음**.
- **명령행 인수 `sys.argv` (Lecture 10-2 (1) 보충 도식)**:
  - `python fibo.py 50` 실행 시 `sys.argv[0]`은 `"fibo.py"`, `sys.argv[1]`은 `"50"` (문자열이므로 `int(sys.argv[1])` 변환 필수!).

### 9.3 주요 표준 라이브러리 (`copy`, `random`, `sys`, `time`, `calendar`)
| 모듈 | 핵심 함수·속성 | 동작 및 주의사항 |
| :--- | :--- | :--- |
| **`copy`** | `copy.deepcopy(obj)` | 얕은 복사(참조만 복사) vs 깊은 복사(객체까지 완전 복제 → `clone[0]` 변경해도 원본 불변!) |
| **`random`** | `randint(1, 6)` | **1 이상 6 이하** 정수 (양끝 모두 포함!) `[함정 주의]` |
| | `random()` | **0.0 이상 1.0 미만** 실수 (`* 100` → 0~100 미만) |
| | `choice(myList)` | 시퀀스에서 원소 1개 무작위 선택 (동전 던지기 Lab: `["head", "tail"]`) |
| | `shuffle(myList)` | **원본 리스트 순서 자체**를 제자리에서 무작위 섞기 |
| | `randrange(0, 101, 3)` | 0 이상 **101 미만** 범위에서 3씩 증가하는 수 중 1개 선택 |
| **`sys`** | `sys.prefix`, `sys.executable`, `sys.argv` | 파이썬 설치(가상환경) 경로, `python.exe` 실행파일 경로, 명령행 인수 리스트 |
| **`time`** | `time.time()` | 현재 시각(초 단위 타임스탬프). `end - start`로 알고리즘 실행 시간 측정 |
| **`calendar`** | `calendar.month(2016, 8)` | 지정 연·월의 달력 문자열 반환 |

---

## Lecture 11 ~ Lecture 13. Matplotlib 시각화 & NumPy 수치·행렬 연산

### 10.1 Matplotlib (`matplotlib.pyplot as plt`) 그래프 기초
- **선 그래프 (`plt.plot`)**:
  - `plt.plot(Y)`: X축을 자동으로 `0, 1, 2, ...`로 설정.
  - `plt.plot(X, Y1, X, Y2)` 또는 `plt.plot(X, Y1, label="Seoul"); plt.plot(X, Y2, label="Busan")`으로 다중 그래프 작성.
  - 축·제목·범례: `plt.xlabel("day")`, `plt.ylabel("temperature")`, `plt.title("...")`, `plt.legend(loc="upper left")`, 출력은 `plt.show()`.
  - 스타일 포맷: `"sm"` = 사각형 마커(`s`) + 자홍색(`m`) 점 그래프, 또는 `linestyle="dotted", color="m", marker="s"`.
- **막대·히스토그램·3D 그래프**:
  - 막대 그래프: `plt.bar(X, Y)`
  - 히스토그램: `plt.hist(numbers, bins=20)`, 크기 설정 `plt.figure(figsize=(10, 6))`
  - 3차원 그래프: `axis = plt.axes(projection='3d')` → `axis.plot3D(X, Y, Z)`

### 10.2 NumPy 기초: `list` vs `ndarray` vs 딥러닝 `Tensor` & 브로드캐스팅
- **왜 NumPy(`import numpy as np`)를 쓰는가?**
  - `scikit-learn`, `TensorFlow` 등 AI/데이터 과학 패키지의 기반.
  - **메모리 구조 차이 (Lecture 12 보충)** `[강의 강조]`:
    - Python `list`: 연속 공간에 **객체 참조(포인터)**만 저장하고 실제 데이터 객체는 메모리에 흩어져 있음.
    - NumPy `ndarray`: **동일 자료형의 실제 데이터**를 연속된 메모리 공간에 직접 저장 → 고속 벡터 연산 가능!
  - **연산자 차이 (`A=[1,2,3], B=[4,5,6]`)** `[함정 주의]`:
    - `list`: `A + B` → `[1, 2, 3, 4, 5, 6]` (연결), `A * 2` → `[1, 2, 3, 1, 2, 3]` (반복).
    - `ndarray`: `A + B` → `array([5, 7, 9])` (원소별 덧셈), `A * 2` → `array([2, 4, 6])` (원소별 곱셈).
  - **NumPy `ndarray` vs 딥러닝 `Tensor` (Lecture 12 보충)**: 다차원 표현·원소별/행렬 연산·브로드캐스팅·CPU 연산은 둘 다 지원하지만, **GPU 가속·자동 미분(Autograd)·연산 그래프 추적·역전파(Backpropagation)**는 딥러닝 Tensor만 자체 지원!
- **브로드캐스팅(Broadcasting)**: 서로 다른 shape의 배열이나 배열-스칼라 간 연산 시, 데이터를 실제 복제하지 않고 작은 쪽을 큰 배열 형태에 맞춰 확장한 것처럼 원소별 연산을 수행 (`(F - 32) * 5 / 9`, `(2, 3) + (3,)` → `(2, 3)`, BMI `np_weights / (np_heights ** 2)`).
- **데이터 생성 함수 비교**:
  - `np.arange(1, 10, 2)` → `array([1, 3, 5, 7, 9])` (종료값 10 **미포함**, 간격 지정).
  - `np.linspace(0, 10, 100)` → 0부터 10(**포함!**)까지 균등 간격으로 **100개** 생성.
  - `np.ones(10)` → 1로 채워진 길이 10 배열 생성.

### 10.3 NumPy 난수·통계·인덱싱·선형대수 (Lecture 13)
- **난수 시드 (`np.random.seed(100)`)**: 반복 실행 시 동일한 난수를 얻어 **실험의 재현성(Reproducibility)** 확보 및 알고리즘 성능 비교·디버깅에 사용.
- **균일분포 vs 정규분포 난수 비교 (Lecture 13 보충)** `[강의 강조]`:
  | 구분 | `np.random.rand(d0, d1)` | `np.random.randn(d0, d1)` | `np.random.normal(loc, scale, size)` |
  | :--- | :--- | :--- | :--- |
  | **분포** | 균일분포 (Uniform) | 표준정규분포 N(0, 1) | 임의 정규분포 N(loc, scale²) |
  | **범위** | [0, 1) (음수·1초과 불가) | (-∞, +∞) (음수·1초과 가능) | (-∞, +∞) |
  | **평균 / 표준편차** | 평균 `0.5` / 표준편차 약 `0.2887` | 평균 `0` / 표준편차 `1` | 기본 `loc=0.0`, `scale=1.0`, `size=None` |
  - 평균 `m`, 표준편차 `sigma` 변환 공식: **`m + sigma * np.random.randn(5)`** (예: `10 + 2 * np.random.randn(10000)`).
- **통계 메소드 & `axis` 방향** `[함정 주의]`:
  - `scores.sum()`, `min()`, `max()`, `mean()`, `std()`, `var()`.
  - `scores.mean(axis=0)`: 행(axis 0) 방향으로 내려가며 집계 → **각 열(과목별) 평균** 반환!
- **대표 Lab 핵심 수식**:
  - 잡음 직선: `pure = np.linspace(1, 10, 100); noise = np.random.normal(0, 1, 100); signal = pure + noise`
  - 사인 함수: `X = np.linspace(-2*np.pi, 2*np.pi, 100); Y1 = np.sin(X); Y2 = 3 * np.sin(X)`
  - **MSE(평균제곱오차)**: `MSE = (1/n) * np.sum(np.square(ypred - y))` (`ypred=[1,0,0,0,0]`, `y=[0,1,0,0,0]`, `n=5` → `0.4`)
- **슬라이싱 & 논리적(불리언) 인덱싱**:
  - 2D 슬라이싱: `a[0:2, 1:3]` (0~1행, 1~2열 추출).
  - 논리적 인덱싱: `ages[ages > 20]` (조건이 `True`인 원소만 1차원 배열로 추출! 2차원 `a[a > 5]`도 1차원 `array([6, 7, 8, 9])` 반환!).
- **선형대수 (LAPACK 기반)**:
  - 전치행렬: `x.transpose()` 또는 `x.T`
  - 역행렬: `np.linalg.inv(x)` / 행렬 곱: `np.dot(x, y)`
  - 연립선형방정식 `Ax = b` 풀기: `np.linalg.solve(a, b)` (예: `3x₀ + x₁ = 9`, `x₀ + 2x₁ = 8` → `array([2., 3.])`).


---

## 실습 심화 보강 (프로그래밍 언어 실습 1~10장 HWP 핵심)

### S.1 이스케이프 문자·문자열 검사·핵심 알고리즘 패턴
- **이스케이프 문자 & `print(..., end="")`**:
  - `\n`(줄바꿈), `\t`(탭), `\"`(큰따옴표 출력), `\\`(백슬래시 1개 출력).
  - `print(s[3], end="")`처럼 `end=""`를 지정하면 자동 줄바꿈 없이 이어서 출력한다 (문자열 역순 출력·구구단 가로 출력·369 게임 `짝!` 출력에 활용).
- **핵심 수치·문자열 알고리즘**:
  - **동전·지폐 교환기 (`money.py`, `money1.py`)**: 큰 단위부터 몫(`//`)으로 개수를 구하고 나머지(`%`)로 잔액을 갱신한다 (`c500 = money // 500; money = money % 500`).
  - **가우스 합 공식 (`lab04-04.py`)**: 1부터 `n`까지 정수 합 = `(1 + n) * (n / 2)`.
  - **최대공약수 (`lab04-06.py`)**: `import math` → `result = math.gcd(g, b)` (선물 상자 최대 개수 분배).
  - **문자열 유효성 검사** `[강의 강조]`:
    - `user_input.isdigit()`: 문자열이 숫자 문자로만 이루어졌는지 검사 (`number_game.py` 입력 방어).
    - `pwd.isalnum()`: 문자열이 영문자·한글·숫자로만 이루어졌는지 검사 (`lab08-04.py` 비밀번호 규칙: `len(pwd) >= 8 and pwd.isalnum()`).
- **`for ~ else` 구문 (`ch07_19.py`, `number_game.py`)** `[함정 주의]`:
  - `for` 루프가 `break`로 중간 탈출하지 않고 **끝까지 정상 완료되었을 때만** `else:` 블록이 실행된다! (`break`로 정답을 맞히고 빠져나가면 `else:`는 실행되지 않음.)
- **날짜·시간 계산 (`lab08-03.py`)**:
  ```python
  from datetime import datetime, timedelta
  nowDate = datetime.now()
  afterDate = nowDate + timedelta(days=100)  # 100일 기념일 계산
  ```
- **파일 입출력 심화 (`lab09-01` ~ `lab09-04`)** `[강의 강조]`:
  - **Raw String 경로**: 윈도우 경로 백슬래시(`\`) 이스케이프 충돌 방지를 위해 `open(r"C:\Users\...\myData1.txt", "r", encoding="UTF-8")` 사용.
  - **파일 복사 (`lab09-02.py`)**: `inList = inFile.readlines()`로 읽고 `for inStr in inList: outFile.writelines(inStr)`로 기록.
  - **시저 암호화·복호화 (`lab09-03.py`, `lab09-04.py`)**:
    - 암호화: `num = ord(ch); num += 100; secure += chr(num)` (`ord()` = 문자→유니코드 정수, `chr()` = 정수→문자).
    - 복호화: `num = ord(ch); num -= 100; original += chr(num)`.
- **Turtle 그래픽 핵심 API (`lab02-04`, `lab03-04`, `lab05-03`, `ex06-01`, `ex08-01`, `lab10-03`)**:
  - 기본 이동·펜: `turtle.shape("turtle")`, `forward(d)`, `left(deg)`/`right(deg)`, `penup()`(이동 시 선 안 그림), `pendown()`, `goto(x, y)`, `pencolor("red")`, `pensize(5)`, `speed(5)`.
  - 창 설정·좌표·도장·글씨: `screensize(w, h)`, `setup(w, h)`, 현재 좌표 조회 `turtle.xcor()`/`turtle.ycor()`, 도장 찍기 `turtle.stamp()`, 텍스트 출력 `turtle.write(text, font=("맑은고딕", 20, "bold"))`, 종료 대기 `turtle.done()`.

---

## 실습 11장. 외부 라이브러리 — Pillow(PIL) & Pygame

### 11.1 Pillow (`PIL`) 이미지 처리 (`ex11-1` ~ `lab11-1`)
- **임포트**: `from PIL import Image, ImageFilter, ImageEnhance, ImageOps`
- **이미지 열기·표시·저장**:
  ```python
  img = Image.open("photo/picture01.jpg")
  img.show()
  img.save("photo/output01.jpg")
  ```
- **핵심 변환·효과 메소드 총정리** `[강의 강조]`:
  | 기능 | 코드 | 주의 / 포인트 |
  | :--- | :--- | :--- |
  | **좌우 반전** | `img.transpose(Image.FLIP_LEFT_RIGHT)` | 원본 수정 X, 변환된 새 이미지 반환 → `img = ...` 재대입 필수 |
  | **상하 반전** | `img.transpose(Image.FLIP_TOP_BOTTOM)` | `FLIP_TOP_BOTTOM` 상수 사용 |
  | **회전** | `img.rotate(45, expand=True)` | `[함정 주의]` `expand=True` 생략 시 모서리가 잘릴 수 있음! |
  | **잘라내기** | `img.crop((100, 100, 600, 600))` | 좌표 4개를 **튜플** `(left, upper, right, lower)`로 전달! |
  | **밝기 조절** | `ImageEnhance.Brightness(img).enhance(3.0)` | `> 1.0` 밝게 (`3.0`), `< 1.0` 어둡게 (`0.4`), `1.0` 원본 |
  | **흑백 변환** | `ImageOps.grayscale(img)` | `ImageOps` 모듈 사용 |
  | **엠보싱** | `img.filter(ImageFilter.EMBOSS)` | 양각(입체) 효과 |
  | **연필 스케치** | `img.filter(ImageFilter.CONTOUR)` | 윤곽선 스케치 효과 |
  | **경계선 추출** | `img.filter(ImageFilter.FIND_EDGES)` | 엣지 검출 효과 |

### 11.2 Pygame 게임 프로그래밍 (`code11-1` ~ `lab11-2`)
- **기본 뼈대와 게임 루프 구조** `[강의 강조]`:
  ```python
  import pygame, random, sys

  pygame.init()                                      # 1. Pygame 초기화
  monitor = pygame.display.set_mode((500, 700))      # 2. 게임 화면 크기 설정
  turtle = pygame.image.load('turtle.png')           # 3. 이미지 로드
  turtle = pygame.transform.scale(turtle, (100, 100))# 4. 이미지 크기 조절
  tx, ty = 200, 300

  while True:                                        # 5. 무한 게임 루프
      monitor.fill(color)                            # 배경 채우기
      monitor.blit(turtle, (tx, ty))                 # 지정 좌표에 이미지 그리기
      pygame.display.update()                        # 화면 갱신 (필수!)

      for e in pygame.event.get():                   # 6. 이벤트 큐 순회
          if e.type in [pygame.QUIT]:                # 창 닫기(X) 클릭 시
              pygame.quit()
              sys.exit()
          if e.type in [pygame.KEYDOWN]:             # 키보드 누름 이벤트
              if e.key == pygame.K_LEFT:  tx -= 10
              elif e.key == pygame.K_RIGHT: tx += 10
              elif e.key == pygame.K_UP:    ty -= 10
              elif e.key == pygame.K_DOWN:  ty += 10
              elif e.key == pygame.K_SPACE:          # 홍길동 거북이 순간이동
                  tx = random.randint(0, 500)
                  ty = random.randint(0, 700)
  ```
- `[함정 주의]`
  - `pygame.display.update()`를 호출하지 않으면 `fill()`과 `blit()`으로 그린 내용이 실제 화면에 반영되지 않는다.
  - 창 닫기(`pygame.QUIT`) 이벤트를 처리하지 않으면 창 X 버튼을 눌러도 프로그램이 종료되지 않으며, 종료 시 `pygame.quit()`과 `sys.exit()`를 함께 호출한다.

---

## 실습 12장. GUI 프로그래밍 — `tkinter`

### 12.1 윈도우 기본 설정과 주요 위젯 (`code12-01` ~ `code12-06`)
- **최소 실행 구조**: `from tkinter import *` → `root = Tk()` → 위젯 생성 및 배치 → `root.mainloop()` (이벤트 루프 실행).
- **윈도우 속성**:
  - `root.title("창조절 연습")`: 제목 표시줄 텍스트
  - `root.geometry("500x200")`: 초기 가로×세로 픽셀 크기 (`"가로x세로"` 문자열!)
  - `root.resizable(width=False, height=False)`: 창 크기 조절 잠금
- **핵심 위젯 5종** `[강의 강조]`:
  | 위젯 | 핵심 생성 문법 및 주요 옵션 | 상태 읽기 / 갱신 |
  | :--- | :--- | :--- |
  | **`Label`** | `Label(root, text="...", font=("궁서체", 30), fg="red", bg="yellow", width=20, height=5, anchor=CENTER)` | `label1.configure(text="벤츠")` |
  | **`Button`** | `Button(root, text="클릭하세요", fg="red", command=myFunc)` | `[함정 주의]` `command=myFunc` (괄호 `()` 금지!) |
  | **`Checkbutton`** | `chk = IntVar(); Checkbutton(root, text="...", variable=chk, command=myFunc)` | `chk.get()` (`0` = OFF, `1` = ON) |
  | **`Radiobutton`** | `myVar = IntVar(); Radiobutton(root, text="벤츠", variable=myVar, value=1, command=myFunc)` | 같은 `variable` 공유 시 택1 그룹 형성, `myVar.get()`으로 선택된 `value` 조회 |
  | **`Entry`** | `e1 = Entry(w, width=10)` (한 줄 텍스트 입력창) | `e1.get()`(문자열 반환), `e.delete(0, END)`(전체 삭제), `e.delete(len(s)-1, END)`(마지막 1글자 삭제), `e.insert(0, str)`(삽입) |

### 12.2 배치 관리자 (`pack` vs `grid`)와 GUI 계산기 (`code12-07` ~ `gui-calc-3`)
- **`pack()` 배치**:
  - 방향: `side=LEFT`, `RIGHT`, `TOP`, `BOTTOM`
  - 채우기·여백: `fill=X` (가로 폭 가득 채우기), `padx=10, pady=10` (좌우/상하 바깥 여백)
- **`grid()` 격자 배치**:
  - 행·열 지정: `l1.grid(row=0, column=0, columnspan=2)` (`columnspan`으로 여러 열 병합!)
  - `[함정 주의]` 같은 부모 컨테이너 안에서 `pack()`과 `grid()`를 섞어 쓰면 오류가 발생한다!
- **GUI 계산기 패턴 (`gui-calc-1.py`, `gui-calc-3.py`)**:
  - 입력창 `Entry`에서 `float(e1.get())`으로 숫자를 읽거나, 수식 문자열을 누적한 뒤 `=` 버튼에서 `str(eval(s))`로 계산하고 `disp.delete(0, END)` 후 `disp.insert(0, s)`로 결과를 출력한다.

### 12.3 메뉴바(`Menu`)와 대화상자(`messagebox`·`simpledialog`·`filedialog`) (`code12-16` ~ `code12-19`)
- **메뉴 계층 구조** `[강의 강조]`:
  ```python
  mainMenu = Menu(root)
  root.config(menu=mainMenu)                             # 윈도우에 메인 메뉴 장착
  fileMenu = Menu(mainMenu)
  mainMenu.add_cascade(label="파일", menu=fileMenu)      # 상위 드롭다운 연결
  fileMenu.add_command(label="열기", command=func_open)  # 하위 실행 항목 추가
  fileMenu.add_separator()                               # 구분선 추가
  fileMenu.add_command(label="종료", command=func_exit)  # func_exit: root.quit(); root.destroy()
  ```
- **3대 표준 대화상자**:
  1. **알림 메시지박스**: `from tkinter import messagebox` → `messagebox.showinfo("제목", "메시지")`
  2. **정수 입력 대화상자**: `from tkinter.simpledialog import *` → `askinteger("숫자 입력", "주사위 숫자(1~6)", minvalue=1, maxvalue=6)`
  3. **파일 열기 대화상자**: `from tkinter.filedialog import *` → `askopenfilename(parent=root, filetypes=(("JPG 파일", "*.jpg"), ("모든 파일", "*.*")))`
