# 웹프로그래밍 전체 강의 핵심 정리 (`web_notes.md`)

> **교재 기준**: 황기태, 『명품 HTML5+CSS3+Javascript 웹 프로그래밍』 (생능출판사) 1~11장 핵심 + 9·10·11장 실습문제 풀이 + 12~13장·응용과제 부록 + **1~13장 교재 실습 예제 코드(`웹프로그래밍/예제코드`) 통합본**  
> **표기 안내**: `[강의 강조]`는 슬라이드·예제 핵심 포인트, `[함정 주의]`는 시험 단골 오답 포인트입니다.

---

## 1장. 웹 프로그래밍 개요

### 1.1 웹사이트 구축과 URL 구조
- **웹사이트 구성**: 웹 서버 컴퓨터에 웹 서버 소프트웨어(`HTTPd`), 웹 페이지/이미지/동영상, 데이터베이스, 웹 서버 응용프로그램(로그인·검색·회원관리·주문)을 설치해 브라우저 요청을 처리한다.
- **URL(Uniform Resource Locator) 5대 구성 요소**:
  ```text
  http://www.oracle.com:80/technetwork/java/index.html
  ─────  ────────────── ── ───────────────── ──────────
  프로토콜    서버 주소   포트      경로명        파일 이름
  ```
  | 구성 요소 | 설명 | 예시 |
  | :--- | :--- | :--- |
  | **프로토콜** | 통신 규약 | `http`, `https`, `file`, `ftp`, `telnet`, `mailto` |
  | **서버 주소** | 웹 서버의 도메인명 또는 IP 주소 | `www.oracle.com` |
  | **TCP/IP 포트번호** | 서버 대기 포트 (`HTTP` 기본 `80`, `telnet` `23`) | `:80` (기본 포트 생략 가능) |
  | **경로명** | 웹 서버 내 폴더 경로 | `/technetwork/java/` |
  | **파일 이름** | 요청하는 HTML/자원 파일명 | `index.html` |

### 1.2 HTTP 통신 과정과 웹 페이지 3요소
- **HTTP 세션(1~5단계)**: ① 웹 서버 연결 요청 → ② 연결 수락 → ③ HTML 페이지 요청 → ④ 서버가 파일 읽기 → ⑤ HTML 페이지 전송 → ⑥ 브라우저가 해독 및 출력.
- **웹 페이지 3요소 분리 개발** `[강의 강조]`:
  1. **HTML**: 웹 페이지의 **구조와 내용**
  2. **CSS (Cascading Style Sheet)**: 웹 페이지의 **모양(스타일)**
  3. **JavaScript**: 웹 페이지의 **행동(사용자 인터페이스·응용프로그램)**

### 1.3 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac1-01.html` (CSS 오류 찾기)** & **`prac1-03.html` (HTML/CSS 분리)**:
  ```html
  <style>
    h3 { text-align: center; color: darkred; }
    span { color = blue; font-size: 20px; } /* [함정] '='가 아니라 ':'를 써야 함! */
  </style>
  ```
  - **실행 결과 & 포인트**: `color = blue;`는 CSS 문법 오류로 무시되어 `<span>` 글자색이 파란색으로 바뀌지 않고, 뒤에 정상 작성된 `font-size: 20px;`만 적용된다. 올바른 표기는 `color: blue;`.
  - **브라우저 등장 순서** (`연습문제01`): `WorldWideWeb`(최초) → `Netscape Navigator` → `Internet Explorer` → `Opera`/`Firefox` → `Safari` → `Chrome`.

---

## 2장. HTML5 기본 문서 만들기

### 2.1 HTML5 기본 구조와 태그 특징
- **문자 인코딩**: HTML·CSS·JS 파일 모두 **UTF-8**로 저장 (`<meta charset="utf-8">`).
- **필수 구조**: `<!DOCTYPE html>` (HTML5 지시어), `<html>`, `<head>`, `<title>`, `<body>`.
- **태그 규칙**:
  - 시작+종료 태그(`<html>...</html>`)와 시작 태그만 있는 빈 태그(`<br>`, `<hr>`, `<img>`, `<meta>`, `<link>`, `<base>`)가 있다.
  - 태그 이름과 속성 이름은 **대소문자를 구분하지 않음** (`<HTML>` = `<html>`).
  - `[함정 주의]` 속성값 앞뒤에 불필요한 공백(`width=" 100"`)은 HTML5 표준에 어긋난다.
  - 주석: `<!-- 주석 내용 -->` (브라우저 화면에 출력되지 않음).

### 2.2 텍스트·엔터티·블록/인라인·메타데이터
| 태그 | 역할 | 비고 / 함정 포인트 |
| :--- | :--- | :--- |
| `<h1>` ~ `<h6>` | 문단 제목(Heading) | 숫자가 작을수록 글자가 큼 (`h1` 최대) |
| `<p>` | 단락(Paragraph) | 여러 공백·엔터는 **빈칸 1개**로 압축 처리 |
| `<hr>` | 수평선(Horizontal Rule) | 종료 태그 `</hr>` 사용 안 함 |
| `<br>` | 강제 줄바꿈(Line Break) | 빈 태그 (`<br><br>` 시 2줄 이동) |
| `<pre>` | 개발자 입력 포맷 그대로 출력 | 공백·줄바꿈이 그대로 유지됨 |
| `title` 속성 | 모든 태그에 **툴팁(Tooltip)** 지정 | 마우스 올리면 말풍선 출력 |
| `<b>` / `<strong>` | 굵게 / 의미적 강한 강조 | `<em>`·`<i>`(기울임), `<small>`, `<del>`(취소선), `<ins>`(밑줄), `<sup>`(위첨자), `<sub>`(아래첨자), `<mark>`(형광펜) |

- **문자 엔터티(Entity)**: `<` → `&lt;` (`&#60;`), `>` → `&gt;`, `"` → `&quot;` (`&#34;`), 공백 → `&nbsp;`, `÷` → `&divide;`, `√` → `&radic;`, `©` → `&copy;` (`&#169;`), `∑` → `&sum;` (`&#8721;`).
- **블록 태그 vs 인라인 태그** `[강의 강조]`:
  - **블록 태그**: 항상 새 라인에서 시작해 한 줄 전체를 독점 (`<div>`, `<p>`, `<h1>`, `<ul>`, `<table>`). 대표: `<div>`.
  - **인라인 태그**: 블록 안에서 일부로 배치되며 줄바꿈 없음 (`<span>`, `<a>`, `<img>`, `<strong>`). 대표: `<span>`.
- **메타데이터 태그 (`<head>` 내부 작성)**: `<base>`, `<link>`, `<script>`, `<style>`, `<title>`, `<meta>`. (`<script>`는 `<body>` 내에도 작성 가능!)
  - `<base href="http://www.mysite.com/score/">`: 문서 내 상대 URL의 기본 경로 지정.
  - `<link type="text/css" rel="stylesheet" href="mystyle.css">`: 외부 스타일시트 연결.
  - `<meta name="author|description|keywords" content="...">`, `<meta charset="utf-8">`.

### 2.3 이미지·리스트·표
- **이미지 `<img>`**: `src`(BMP·GIF·PNG·JPG·animated-GIF), `width`, `height`, `alt`(이미지 로드 실패 시 대체 텍스트 출력).
- **리스트 3종**:
  - 순서 있는 리스트 `<ol type="1|A|a|I|i" start="n">` + `<li>` (`</li>` 생략 가능)
  - 순서 없는 리스트 `<ul>` + `<li>`
  - 정의 리스트 `<dl>` + `<dt>`(용어) + `<dd>`(설명)
- **표 `<table>`** `[강의 강조]`:
  ```html
  <table border="1">
    <caption>1학기 성적</caption> <!-- 반드시 table 첫 번째 자식으로 삽입 -->
    <thead><tr><th>이름</th><th>HTML</th></tr></thead>
    <tfoot><tr><th>합</th><th>175</th></tr></tfoot>
    <tbody><tr><td>황기태</td><td>80</td></tr></tbody>
  </table>
  ```
  - `[함정 주의]` `<caption>`은 `<table>` 바로 아래 **첫 번째**로 넣으며, `<tfoot>`을 `<tbody>` 앞에 써도 브라우저는 표 맨 아래에 출력한다.

### 2.4 하이퍼링크·인라인 프레임·미디어
- **하이퍼링크 `<a>`**:
  - 기본 색상: 미방문 `blue`(밑줄) → 방문 후 `purple` → 누르는 동안(`active`) `red`.
  - **앵커 이동**: `<h3 id="love">` 정의 후 `<a href="#love">`로 같은 페이지 내 특정 위치로 점프.
  - **파일 다운로드**: `<a href="media/Elvis.png" download>` (`download` 속성).
- **`target` 속성 값 5가지** (`<base>`, `<a>`, `<area>`, `<form>`에서 사용):
  | `target` 값 | 출력 대상 윈도우 |
  | :--- | :--- |
  | `_blank` | 새로운 브라우저 윈도우(탭) |
  | `_self` | 현재 윈도우(프레임) |
  | `_parent` | 바로 위 부모 윈도우 |
  | `_top` | 모든 프레임을 제거하고 최상위 브라우저 윈도우 |
  | `윈도우이름` | `name` 속성이 일치하는 대상 `<iframe>` 또는 윈도우 |
- **인라인 프레임 `<iframe>`**:
  - HTML 페이지 안에 다른 HTML 페이지 삽입 (`src`, `name`, `width`, `height`).
  - `[함정 주의]` `srcdoc="<html><body>hello</body></html>"` 속성이 있으면 **`src` 속성은 무시**된다!
  - 프레임 계층: `right` 프레임 안에 `upper`, `lower`가 있으면 `upper`의 `parent`는 `right`, `top`은 최상위 브라우저 윈도우.
- **HTML5 표준 미디어 (`<video>`, `<audio>`)**:
  - 플러그인 없이 재생 가능 (비표준 미디어는 `<embed>`, `<object>` 사용).
  - `<source src="..." type="video/mp4">` 또는 `type="audio/mpeg"`·`audio/ogg`로 브라우저별 선택 재생 지원.
  - 주요 속성: `controls`(제어 버튼), `loop`(반복), `muted`, `width`/`height`.
  - `[함정 주의]` 최신 브라우저는 보안 정책상 `autoplay`가 기본 차단되어 사용자가 직접 재생 버튼을 눌러야 작동한다.

### 2.5 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac2-01.html` (엔터티 기호 + `<pre>` 시 출력)** / **`prac2-03.html` (표 이미지)** / **`prac2-05.html` (`_blank`)** / **`prac2-07.html` (오디오)**:
  ```html
  <p>아침 온도는 15&deg;이었다. 물의 &half;을 마셨고 약수터 &lsh; 사인과 가곡&sung;이 떠올랐다.</p>
  <pre>
    산길을 간다. 말없이
    호올로 산길을 간다
  </pre>
  <p>&copy; Copyright(c) 황기태 &phone; 010-0000-9999</p>

  <a href="http://www.webprogramming.co.kr" target="_blank">웹프로그래밍 사이트</a>
  <audio src="media/Aegukga.mp3" loop controls></audio>
  ```
  - **핵심 동작**: `<pre>` 내부는 탭·공백·줄바꿈이 그대로 유지되며, `target="_blank"`는 매 클릭마다 새 탭/창으로 링크를 연다. `<audio>`의 `loop controls`는 제어 버튼을 표시하고 끝나면 반복 재생한다.
  - `[함정 주의]` (`연습문제02`): `src:shrek.png`처럼 `=` 대신 `:`을 쓰면 오류이며, `<video>` 안에 `<source>` 여러 개(mp4→ogg)를 두면 브라우저가 재생 가능한 첫 번째 포맷을 선택한다.

---

## 3장. HTML5 문서 구조화와 웹 폼

### 3.1 시맨틱 웹과 시맨틱 태그
- **시맨틱(Semantic) 태그의 목적**: 검색엔진·기계가 문서의 구조와 의미를 쉽게 파악하도록 구조화.
- `[함정 주의]` 시맨틱 태그는 **위치·색·모양을 자동으로 결정하지 않으며**, 개발자가 CSS3로 직접 배치(`float`, `width`, `height` 등)를 지정해야 한다.
- **문서 구조 시맨틱 태그**:
  - `<header>`: 페이지/섹션 머리말(제목·소개·배경 `<audio>` 권장)
  - `<nav>`: 하이퍼링크·목차 메뉴 영역
  - `<section>`: 장/절을 묶는 본문 영역 (`<h1>~<h6>` 제목 포함)
  - `<article>`: 독립적인 콘텐츠(보조 기사·포스트·댓글; 내부에 여러 `<section>` 가능)
  - `<aside>`: 본문에서 벗어난 노트·팁·관련 기사(주로 좌/우 배치)
  - `<footer>`: 꼬리말(저자·저작권)
- **기타 시맨틱 태그**:
  - **블록**: `<figure>` + `<figcaption>`(사진·코드·도표 캡션 블록화), `<details>` + `<summary>`(클릭으로 접기/펼치기 Q&A).
  - **인라인**: `<mark>`(형광펜 강조), `<time>`(시간 표시), `<meter value="0.8" max="1.0">`(주어진 범위 데이터량), `<progress value="2" max="10">`(작업 진행 정도).
- **HTML5에서 제거된 태그** `[함정 주의]`:
  `<big>`, `<center>`, `<dir>`, `<font>`, `<tt>`, `<u>`, `<xmp>`, `<acronym>`, `<applet>`, `<basefont>`, `<frame>`, `<frameset>`, `<noframes>`, `<strike>`.

### 3.2 웹 폼(`<form>`)과 입력 요소
- **`<form name="..." action="서버URL" method="get|post">`**:
  - `submit` 클릭 시 `action`의 웹 서버 응용프로그램에 `name=value` 쌍 전송 (예: `search.naver?query=Elvis`).
- **핵심 폼 요소 비교표**:
  | 요소 / 타입 | 기능 및 핵심 속성 |
  | :--- | :--- |
  | `<input type="text">` / `password` | 한 줄 입력 / 암호 입력 (`size`, `value`, `maxlength`, `placeholder`) |
  | `<textarea cols="20" rows="5">` | 여러 줄 텍스트 입력 |
  | `<input type="text" list="id">` + `<datalist id="id">` | 자동완성 목록 제공 (`input`의 `list`와 `datalist`의 `id`를 일치시킴!) |
  | `<input type="button\|submit\|reset\|image">` / `<button type="...">` | 일반·전송·초기화·이미지 버튼 |
  | `<input type="checkbox" checked>` | 다중 선택 (초기 선택: `checked`) |
  | `<input type="radio" name="grp" checked>` | 단일 선택 — **`name` 속성값이 같아야** 하나의 그룹 형성! |
  | `<select>` + `<option value="..." selected>` | 드롭다운 콤보박스 (초기 선택: **`selected`**, `checked` 아님!) |
  | `<label>` / `<label for="id">` | 캡션과 폼 요소 결합 (캡션·이미지 클릭 시에도 선택 처리) |
  | `<input type="color" value="#00BFFF">` | 컬러 다이얼로그 (`#rrggbb` 16진수 8비트씩 00~FF) |
  | `month` / `week` / `date` / `time` / `datetime-local` | 시간·날짜 전용 입력 (`2022-W09`, `2022-03-01T21:30:10.32`) |
  | `number` / `range` | 스핀 버튼(`min`, `max`, `step`) / 슬라이드바(`min`, `max`, `list`) |
  | `email` / `url` / `tel` / `search` | 형식 검증 텍스트 입력 (`placeholder`로 힌트 제공) |
  | `<fieldset>` + `<legend>` | 폼 요소들을 테두리 그룹박스로 묶고 제목(`legend`) 표시 |

### 3.3 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac3-03.html` (로그인 `<fieldset>` + `<label>`)** & **`prac3-05.html` (도형 서식 폼)**:
  ```html
  <fieldset>
    <legend>도형 서식 입력</legend>
    <label>선종류
      <select size="3">
        <option>선없음</option><option>실선</option><option>점선</option>
      </select>
    </label>
    <label>선두께 <input type="number" min="1" max="50" step="1"></label>
    <label>선색 <input type="color" value="#00bfff"></label>
    <label>투명도(0~100):
      <input type="range" list="transparency" min="0" max="100">
      <datalist id="transparency">
        <option value="0" label="투명">
        <option value="50" label="중간">
        <option value="100" label="불투명">
      </datalist>
    </label>
  </fieldset>
  ```
  - **핵심 동작**: `<select size="3">`은 드롭다운 대신 **3개 항목이 한눈에 보이는 리스트박스**로 출력된다. `<input type="range" list="transparency">`는 같은 `id`의 `<datalist>` 눈금(0, 50, 100)과 연동된다. `<label>`로 `<input>`을 감싸면 `for`/`id` 없이도 캡션 클릭 시 입력 요소에 포커스된다.

---

## 4장. CSS3로 웹 페이지 꾸미기

### 4.1 스타일시트 작성 3가지 방법과 Cascading 규칙
- **문법**: `셀렉터 { 프로퍼티 : 값; }` (대소문자 구분 없음, 주석은 `/* ... */`만 가능 — `//` 불가!).
- **적용 방법 3가지**:
  1. `<head>` 안 `<style>...</style>` 태그 (여러 개 작성 가능, 합쳐 적용)
  2. HTML 태그 인라인 `style="..."` 속성 (해당 태그에만 적용)
  3. 외부 `.css` 파일 작성 후 `<link rel="stylesheet" type="text/css" href="mystyle.css">` 또는 `<style>@import url(mystyle.css);</style>`로 불러오기 (외부 `.css` 파일 안에는 `<style>` 태그를 쓰지 않음!)
- **상속(Inheritance)**: 자식 태그는 부모 태그의 `color`, `font-*` 등 스타일을 상속받는다.
- **스타일 합치기(Cascading) 및 오버라이딩 우선순위** `[강의 강조]`:
  > **낮음 → 높음**: `1. 브라우저 디폴트 스타일` < `2. 외부 스타일시트 파일` < `3. <style> 태그` < `4. 태그의 style 속성(인라인)`  
  > 충돌하지 않는 프로퍼티는 모두 **합쳐지고**, 같은 프로퍼티가 충돌하면 우선순위가 높은 쪽이 **덮어쓴다(오버라이딩)**.

### 4.2 CSS3 셀렉터(Selector) 총정리
| 셀렉터 유형 | 문법 예시 | 적용 대상 |
| :--- | :--- | :--- |
| **태그 이름** | `h3, li { color: brown; }` | 모든 `<h3>`, `<li>` 태그 |
| **class** | `.warning { color: red; }` / `body.main` | `class="warning"`인 모든 태그 / `class="main"`인 `<body>` |
| **id** | `#list { background: mistyrose; }` | `id="list"`인 유일한 태그 (`div#etc`는 `<p id="etc">`에 적용 불가!) |
| **자식 (`>`)** | `div > strong` | `<div>`의 **직계 자식**인 `<strong>`만 적용 |
| **자손 (공백)** | `ul strong` | `<ul>` 아래 **모든 후손**(자식+손자…) `<strong>`에 적용 |
| **전체 (`*`)** | `* { color: green; }` | 페이지의 모든 태그 |
| **속성** | `input[type=text]` | `type="text"` 속성이 일치하는 `<input>` |
| **가상 클래스** | `a:visited`, `li:hover`, `h3:first-letter`, `input:focus` | 특정 상태·조건일 때만 적용 |

### 4.3 색·텍스트·폰트·단위
- **색 표현 3법**: 16진수 `#8A2BE2`, 십진수 `rgb(138, 43, 226)`, 표준 색 이름 140종(`blueviolet`, `mistyrose` 등).
- **텍스트**: `text-indent`(들여쓰기 `3em`), `text-align`(`left`/`right`/`center`/`justify`), `text-decoration`(`none`/`underline`/`overline`/`line-through` — 링크 밑줄 제거 시 `none`).
- **단위 함정** `[함정 주의]`: HTML5 CSS에서는 `font-size: 3;`처럼 **단위를 생략하면 오류**(무시됨)! 반드시 `px`, `em`, `%` 등 명시.
- **폰트 단축 속성**: `font: [font-style] [font-weight] font-size font-family;` (`font-size`와 `font-family`는 필수! 예: `font: italic bold 40px consolas, sans-serif;`).

### 4.4 박스 모델·배경·그림자·커서
- **박스 모델 4계층 (안 → 밖)**: `Content(width/height)` → `Padding(내부 여백)` → `Border(테두리)` → `Margin(외부 여백)`.
- **테두리**:
  - 단축: `border: 3px dotted blue;` (`width style color`).
  - 스타일: `solid`, `dotted`, `dashed`, `double`, `groove`, `ridge`, `inset`, `outset`, `none`/`hidden`(두께 0).
  - **둥근 모서리 `border-radius`**: 시계방향 `좌상 우상 우하 좌하` 순! 값 3개(`0 20px 40px`) → 4번째는 2번째 대칭(`20px`), 값 2개(`0 20px`) → `0 20px 0 20px`.
  - **이미지 테두리 `border-image`**: `border-width`와 `border-style` 먼저 지정 필수! `url("border.png") 30 round|repeat|stretch`.
- **배경 `background`**: `background-color`, `background-image`, `background-position`, `background-size`, `background-repeat`(`repeat-x`/`repeat-y`/`no-repeat`). 단축: `background: skyblue url(...) center center/100px 100px repeat-y;`.
- **그림자 & 커서**:
  - `text-shadow: h-shadow v-shadow [blur] color;` (쉼표로 다중 그림자 가능).
  - `box-shadow: h-shadow v-shadow [blur] [spread] color;`.
  - `cursor`: `crosshair`, `help`, `pointer`, `progress`, `n-resize` 등.

### 4.5 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac4-05.html` (복합 셀렉터·자식`>` vs 자손 공백 우선순위 실전)** `[강의 강조]`:
  ```html
  <style>
    h3, strong, em { color: green; }
    div strong { color: red; }
    div > strong { color: blue; }
    #center strong { background: yellow; }
  </style>
  <div id="center"><strong>박인희</strong></div>
  <div class="indent"><p><em>길</em>을 걷고 ... <strong>꽃</strong>이 ...</p></div>
  ```
  - **실행 결과**:
    - `박인희`: `<div>`의 **직계 자식**이므로 `div strong`(red)과 `div > strong`(blue) 둘 다 일치 → 나중에 선언된 `div > strong`이 이겨 **파란 글자 + `#center strong` 노란 배경**!
    - `길`: `<em>`이므로 **초록 글자(green)**.
    - `꽃`: `<div>` 안의 `<p>` 아래 **손자**이므로 `div > strong`은 불일치, `div strong`만 일치 → **빨간 글자(red)**!
- **`prac4-07.html` (카드 뒤집기 `:hover`)** & **`prac4-09.html` (`text-shadow` vs `box-shadow`)**:
  ```css
  div { width: 100px; height: 140px; background-image: url("media/back.png"); background-size: 100px 140px; }
  div#img:hover { background-image: url("media/spade-7.png"); } /* 마우스 올리면 앞면 이미지로 교체 */
  h2 { color: yellow; text-shadow: 2px 2px 3px blue; }
  img:hover { box-shadow: 0px 0px 5px blue; }
  ```
- `[함정 주의]` (`연습문제04` 오류 모음): ① `=` 대신 `:`, ② 태그 셀렉터에 `<h3>` 금지(`h3`), ③ 하이픈 대신 `_` 금지(`background-color`), ④ 구분자는 `,`가 아니라 `;` + `//` 주석 금지(`/* */`만 가능), ⑤ `rgb(55, 325, 128)`처럼 0~255 범위 초과 금지, ⑥ `##div` 잘못된 셀렉터 금지.

---

## 5장. CSS3 고급 활용

### 5.1 배치 프로퍼티 (`display`, `position`, `float`, `z-index`, `visibility`, `overflow`)
- **`display`**:
  - `block`: 새 줄 시작, 한 줄 독점, `width`/`height` 조절 가능.
  - `inline`: 한 줄에 나란히 배치, `width`/`height` 조절 불가.
  - `inline-block`: 한 줄에 나란히 배치되면서 **`width`/`height`/`margin` 조절 가능**!
  - `none`: 화면에서 **완전히 제거(공간도 차지하지 않음)**.
- **`visibility: hidden` vs `display: none`** `[함정 주의]`:
  - `visibility: hidden`은 보이지 않지만 **원래 차지하던 공간은 그대로 남는다**! 반면 `display: none`은 공간까지 사라진다.
- **`position` 4가지 + `float`**:
  | 프로퍼티 | 기준 및 특징 |
  | :--- | :--- |
  | `position: static` | 디폴트(Normal Flow). `top`/`left`/`right`/`bottom` 무시 |
  | `position: relative` | **원래 Normal Flow 위치** 기준 이동, 원래 공간 유지 |
  | `position: absolute` | 조상(또는 문서) 기준 절대 좌표 배치 (브라우저 크기 변해도 고정) |
  | `position: fixed` | **브라우저 뷰포트(화면)** 기준 고정 (스크롤해도 항상 같은 자리) |
  | `float: left\|right` | 좌/우로 띄우고 주변에 다른 텍스트가 흐르게 함 (`clear: both`로 해제) |
- **`z-index`**: 수직 쌓임 순서(숫자가 클수록 위쪽 출력, `position`이 설정된 요소에 적용).
- **`overflow`**: 박스보다 큰 콘텐츠 처리 — `hidden`(잘라냄), `visible`(넘쳐서 출력), `scroll`(스크롤바 생성).

### 5.2 리스트·표·폼 꾸미기
- **리스트**: `list-style-position`(`inside`/`outside`), `list-style-type`(`disc`/`circle`/`square`/`none`/`upper-roman`/`lower-alpha`/`decimal`), `list-style-image: url(...)`.
- **가로 메뉴바 핵심 패턴 (예제 5-9)**: `ul li { display: inline-block; list-style-type: none; }` + `a { text-decoration: none; }` + `a:hover`.
- **표 꾸미기 (예제 5-10)**:
  - `table { border-collapse: collapse; }` (이중 테두리 하나로 합치기!)
  - `tbody tr:nth-child(even) { background: aliceblue; }` (짝수 행 줄무늬)
  - `tbody tr:hover { background: pink; }` (마우스 올린 행 강조)
- **폼 꾸미기 (예제 5-11)**: `input[type=text]:focus { font-size: 120%; }`, `input:hover, textarea:hover { background: aliceblue; }`.

### 5.3 CSS3 동적 효과 3가지 (애니메이션 · 전환 · 변환)
1. **애니메이션 (`@keyframes` + `animation-*`)**:
   ```css
   @keyframes bomb {
     from { font-size: 500%; } /* 0% */
     to   { font-size: 100%; } /* 100% */
   }
   h3 { animation-name: bomb; animation-duration: 3s; animation-iteration-count: infinite; }
   ```
2. **전환 (`transition`)**: 프로퍼티 값 변화를 서서히 진행 (`span { transition: font-size 5s; }` + `span:hover { font-size: 500%; }`).
3. **2D 변환 (`transform`)**:
   - `rotate(20deg)` (양수=시계방향 회전), `translate(x, y)` / `translateY(100px)`, `scale(3, 1)` (x축 3배, y축 1배), `skew(0deg, -20deg)` (기울임).

### 5.4 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac5-01-1.html` vs `prac5-01-2.html` (`inline-block` vs `inline`의 `width` 차이)** `[함정 주의]`:
  ```css
  /* prac5-01-1: 한 줄에 나란히 배치 + 폭 200px 적용 O */
  div { border: 2px solid yellowgreen; width: 200px; display: inline-block; }

  /* prac5-01-2: 인라인 박스는 width: 200px가 완전히 무시되고 콘텐츠 길이만큼만 차지! */
  div { border: 2px solid yellowgreen; width: 200px; display: inline; }
  ```
- **`prac5-05.html` (`float: left`)** & **`prac5-07.html` (`transition: width 2s`)**:
  ```css
  #floatimg { float: left; margin: 10px; } /* 이미지를 왼쪽 띄우고 오른쪽에 문단 텍스트 흐름 */
  #tran { transition: width 2s; }
  #tran:hover { width: 100%; }             /* 마우스 올리면 2초에 걸쳐 가로 100%로 부드럽게 확장 */
  ```
- **`prac5-09.html` (카푸치노 순서 목록 레이아웃)**:
  ```css
  ol { list-style-type: none; }
  ol li span { position: absolute; color: olivedrab; } /* '1.' 숫자 마커를 왼쪽에 고정 */
  ol li p { padding-left: 50px; }                      /* 설명 문단은 오른쪽 50px 들여써 겹침 방지 */
  ```
- **복합 2D 변환** (`연습문제05`): `transform: rotate(90deg) scale(1, 3);`처럼 공백으로 구분해 여러 변환을 연속 적용한다.

---

## 6장. 자바스크립트 언어

### 6.1 JS 코드 위치 4가지·출력·다이얼로그
- **작성 위치 4곳**: ① HTML 태그 이벤트 리스너 속성(`onmouseover="this.src='...'"`), ② `<script>...</script>` 태그(`<head>`/`<body>` 어디든 여러 번 가능), ③ 외부 `.js` 파일(`<script src="lib.js"></script>` — **src가 있으면 태그 내부에 코드 추가 작성 금지**!), ④ 링크 URL(`href="javascript:alert('...')"`)
- **콘텐츠 출력**: `document.write()` / `document.writeln()` (`writeln()`은 `\n`만 덧붙이므로 HTML에서는 줄바꿈이 아니라 **빈칸 1개** 효과! 줄바꿈은 `<br>` 필요 `[함정 주의]`).
- **다이얼로그 3종**:
  - `prompt("메시지", "디폴트")`: 입력 문자열 리턴 (취소/닫기 시 `null`, 빈 확인 시 `""` — 숫자 계산하려면 `parseInt()` 필요!).
  - `confirm("메시지")`: 확인=`true`, 취소/닫기=`false`.
  - `alert("메시지")`: 경고창 출력(리턴값 없음).

### 6.2 식별자·데이터 타입·변수(`var`/`let`/`const`)와 스코프
- **식별자 규칙**: 첫 글자는 영문자·`_`·`$`만 가능(숫자 시작 불가, 예약어 불가, 대소문자 구분!).
- **데이터 타입**: 숫자(정수·실수 구분 없음), 논리(`true`/`false` — `True` 오류!), 문자열(문자 타입 없음), 객체 레퍼런스, `null`. 변수 선언 시 자료형(`int` 등)을 쓰지 않음.
- **`var` vs `let` vs `const` & 스코프** `[강의 강조]`:
  - **전역변수**: 함수 밖 선언 또는 `var`/`let` 없이 선언(`z = 30;`). 프로그램 전체 생존.
  - **지역변수**: 함수 내 `var`/`let` 선언. 함수 종료 시 소멸.
  - **블록변수**: `if`/`for`/`while` 블록 내 `let`/`const` 선언. 블록 종료 시 소멸 (`var`는 블록 스코프 없음!).
  - `let`은 **동일 변수 재선언 불가**(`var`는 가능해 실수 유발), `const`는 **값 수정 불가 + 재선언 불가 + 블록 범위**.
  - `[함정 주의]` 전역변수와 지역변수 이름이 같을 때 `this.x`로 전역변수에 접근할 수 있는 것은 **`var`로 선언된 전역변수뿐**이며, **`let` 전역변수는 `this`로 접근 불가**!

### 6.3 연산자 함정·제어문·함수·전역함수
- **산술/증감/문자열 함정** `[함정 주의]`:
  - 나눗셈 `/` 결과는 **항상 실수** (`32 / 10 === 3.2`).
  - 전위 `b = ++a` (먼저 증가 후 대입: `a=2, b=2`) vs 후위 `b = a++` (대입 후 증가: `a=2, b=1`).
  - 문자열 `+` 좌→우 결합 순서: `23 + 35 + "abc"` → `"58abc"`, 하지만 `"abc" + 23 + 35` → **`"abc2335"`**!
  - 비트 시프트: `x << 1` (×2 효과), `x >> 1` (부호 유지 ÷2), `x >>> 1` (0 채움 시프트).
- **제어문**:
  - `switch`의 `case` 값에는 리터럴·`const` 상수·상수식(`2+3`)만 권장되며, `break`가 없으면 아래 `case`까지 계속 실행(fall-through).
  - `break`(가장 안쪽 반복문 1개만 탈출) vs `continue`(현재 반복 중단 후 다음 반복 조건/증감으로 점프).
- **전역함수 3종** `[강의 강조]`:
  - `eval("2*3+4*6")` → 수식 문자열을 계산해 `30` 리턴.
  - `parseInt("32")` → `32`, `parseInt("0x32")` → 16진수 해석 `50`, `parseInt("hello")` → `NaN`.
  - `isNaN(값)`: 숫자가 아니면 `true` (`isNaN("32")`는 `false`, `isNaN("hello")`는 `true`!).

### 6.4 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac6-01.html` / `6-1.js` (이벤트 함수에 `this` 전달)**: `<div onmouseover="over(this)" onmouseout="out(this)">`에서 `obj.style.background = "yellow";`로 해당 요소 배경색 변경.
- **`prac6-03-1.html` (중첩 `for` 별 삼각형)** & **`prac6-05.html` (`do-while` 암호 반복)**:
  ```javascript
  for (let i = 1; i <= 5; i++) {
    for (let j = 0; j < i; j++) document.write("*");
    document.write("<br>"); // 1줄당 * 1개 → 2개 → ... → 5개 출력
  }

  let password = "";
  do {
    password = prompt("암호를 대라", "암호");
    if (password == "you") break; // 정답 입력 시 무한루프 탈출
  } while (true);
  document.write("통과!");
  ```
- **`prac6-07.html` (최상위 자릿수와 1의 자릿수 비교)** `[강의 강조]`:
  ```javascript
  let str = prompt("숫자 입력", "0");
  if (isFinite(str)) {               // 유한한 숫자 문자열인지 검사
    let n = parseInt(str);
    if (n > 0) {
      let least = n % 10;            // 1의 자릿수 추출
      let most = 0;
      while (n != 0) {
        most = n % 10;               // 마지막 반복의 나머지가 최상위 자릿수!
        n = Math.floor(n / 10);      // JS 나눗셈은 실수이므로 Math.floor 필수!
      }
      document.write(most == least ? str + ": 같음" : str + ": 다름");
    }
  }
  ```
  - `[함정 주의]` 자바스크립트에서 `n / 10`은 실수(예: `53 / 10 === 5.3`)이므로 자릿수를 줄일 때 반드시 `Math.floor(n / 10)`을 써야 한다! (또한 `prac6-03-2.html`처럼 문자열로 HTML 태그를 쓸 때 `"<table border='1'>"`의 닫는 `>`를 빠뜨리지 않도록 주의).

---

## 7장. 자바스크립트 코어 객체와 배열

### 7.1 객체 3유형 & `Array`
- **JS 객체 3종**: ① **코어 객체**(표준 내장: `Array`, `Date`, `String`, `Math`), ② **HTML DOM 객체**(W3C 표준, HTML 태그 객체화), ③ **BOM 브라우저 객체**(비표준, `window`/`navigator`/`location`/`screen`/`history`).
- **배열 생성**: 리터럴 `let a = [1, 2, 3];` 또는 `new Array(...)` / `new Array(7)` / `new Array()`.
  - 동적 크기이며 여러 타입(숫자·문자열·`Date`·함수) 혼합 저장 가능.
  - `arr.length`는 읽기·**쓰기 모두 가능** (`plots.length = 2` 시 뒤 원소 삭제! 반대로 `String.length`는 **읽기 전용**!).
- **Array 주요 메서드 — 원본 변경 여부 주의!** `[함정 주의]`:
  | 메서드 | 동작 | 원본 배열 변경 |
  | :--- | :--- | :---: |
  | `a.concat(b)` | 두 배열을 연결한 **새 배열** 리턴 | X |
  | `a.join("##")` | 구분자로 이어 붙인 **문자열** 리턴 | X |
  | `a.slice(1, 2)` | 인덱스 1~(2-1) 잘라낸 **새 배열** 리턴 | X |
  | `a.toString()` | 쉼표(`,`)로 연결한 문자열 리턴 | X |
  | **`a.reverse()`** | 배열 순서를 뒤집음 | **O (원본 변경!)** |
  | **`a.sort()`** | 배열을 정렬함 | **O (원본 변경!)** |

### 7.2 `Date`, `String`, `Math` 코어 객체
- **`Date`**:
  - `new Date()` (현재 시각), `new Date(2023, 7, 15)` (**월은 0~11**이므로 `7`은 **8월**! 출력 시 `getMonth() + 1` 필수 `[함정 주의]`).
  - 주요 메서드: `getFullYear()`, `getMonth()`, `getDate()`, `getHours()`, `getMinutes()`, `getSeconds()`, `toLocaleString()`, `toUTCString()`.
- **`String` (불변 객체 — 모든 메서드 실행 후 원본 문자열 불변!)**:
  - `charAt(0)`, `concat()`, `indexOf("s")` (없으면 `-1`, 대소문자 구분!), `slice(5, 8)` (인덱스 5~7), `substr(5, 3)` (인덱스 5부터 **길이 3**), `toUpperCase()`, `replace("and", "or")`, `trim()`, `split(" ")`(배열 리턴).
- **`Math`** (`new Math()` 없이 정적 사용!):
  - `Math.PI`, `Math.sqrt(4)`, `Math.floor(m)`(내림 정수), `Math.random()` (`0 <= r < 1` 실수).
  - **정수 난수 공식** `[강의 강조]`: `0~99` → `Math.floor(Math.random() * 100)` / **`1~9` → `Math.floor(Math.random() * 9) + 1`**.

### 7.3 사용자 객체 만들기 3가지 방법
1. **`new Object()`**: 빈 객체 생성 후 `account.owner = "황기태"; account.deposit = deposit;`처럼 동적 추가.
2. **리터럴 표기법 `{}`** (가장 많이 사용): `let account = { owner: "황기태", balance: 35000, inquiry: function() { return this.balance; } };`.
3. **프로토타입(생성자 함수) + `new`**:
   ```javascript
   function Account(owner, code, balance) {
     this.owner = owner; this.code = code; this.balance = balance;
     this.inquiry = function() { return this.balance; };
   }
   let acc = new Account("황기태", "111", 35000);
   ```

### 7.4 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac7-01.html` (1~100 난수 배열 · 최댓값 · `sort()` 정렬 함정)** `[함정 주의]`:
  ```javascript
  let n = [];
  for (let i = 0; i < 10; i++) n[i] = Math.floor(Math.random() * 100 + 1); // 1~100 정수
  let big = n[0];
  for (let i = 1; i < 10; i++) if (n[i] > big) big = n[i];
  n.sort(); // [함정!] 비교 함수 없는 sort()는 원소를 문자열 사전순으로 정렬 (예: 100이 20보다 앞!)
  ```
  - 숫자를 크기 오름차순으로 정확히 정렬하려면 `n.sort(function(a, b) { return a - b; })`가 필요하다.
- **`prac7-05.html` (문자열 배열 최장·사전순 비교)**:
  ```javascript
  let names = new Array("wonsun", "jaemoonlee", "kitae", "gracehwang");
  // 가장 긴 이름: if (names[i].length > longest.length) longest = names[i]; → "jaemoonlee" (10글자, 동일 길이면 앞 원소 유지)
  // 사전순 가장 앞: if (names[i] < pre) pre = names[i]; → "gracehwang"
  // 사전순 오름차순 정렬: names.sort(); → gracehwang, jaemoonlee, kitae, wonsun
  ```
- **`prac7-07.html` (색상 배열 동적 박스)** & **`prac7-09-1/2/3.html` (`book` 객체 3종)**:
  - `prac7-07.html`: `colorNames` 배열을 순회하며 `"<div style='background-color:" + colorNames[i] + "'>"`를 `document.write()`로 출력 (`div { display: inline-block; }`).
  - `prac7-09-1/2/3.html`: 동일한 `book(title, author, price)` 객체를 ① `new Object()` 동적 프로퍼티 추가, ② `{ title: "HTML5", ... }` 리터럴, ③ `function Book() { this.title = ... }` 생성자 + `new Book()` 3가지 방식으로 비교 구현.
  - `[함정 주의]` (`연습문제07`): `months.length = 5`로 배열 크기를 늘릴 수 있으며(쓰기 가능), 늘어난 빈 슬롯 값은 `undefined`가 된다.

---

## 8장. HTML DOM과 Document

### 8.1 DOM 트리와 구성 요소
- **DOM 트리**: 루트는 **`document`**, 각 HTML 태그당 1개의 DOM 객체(노드)가 부모-자식 관계로 생성된다. DOM 객체 변경 시 브라우저 화면이 즉시 갱신된다.
- **DOM 객체 5대 구성 요소**: ① 프로퍼티(`id`, `tagName`, `innerHTML`), ② 메소드(`click()`, `focus()`, `setAttribute()`), ③ 컬렉션(`children`), ④ 이벤트 리스너(`onclick` 등), ⑤ CSS3 스타일(`style`).
- **관계 프로퍼티**: `parentElement`, `children`, `childElementCount`, `firstElementChild`, `lastElementChild`, `previousElementSibling`, `nextElementSibling`.

### 8.2 DOM 검색·스타일·콘텐츠·동적 구성
- **검색 메서드 3종**:
  - `document.getElementById("id")` → **단일 DOM 객체**
  - `document.getElementsByTagName("span")` → **컬렉션(배열 유사)**
  - `document.getElementsByClassName("place")` → **컬렉션**
- **스타일 동적 변경 (하이픈 → 카멜 표기법!)** `[함정 주의]`:
  - `background-color` → `obj.style.backgroundColor`
  - `font-size` → `obj.style.fontSize`
  - `text-decoration` → `obj.style.textDecoration`
  - `[함정 주의]` `document`는 HTML 요소가 아니므로 `document.style.color = "red"`는 **오류**! (`document.body.style.color` 사용).
- **`innerHTML` & `this`**: 시작·종료 태그 사이 HTML 콘텐츠 동적 교체 (`p.innerHTML = "나의 <img src='puppy.png'> 강아지"`). 태그 이벤트 안에서 `this`는 해당 DOM 객체 자신.
- **`document.open()` / `write()` / `close()` 주의**:
  - 페이지 로딩 완료(`</html>`) 후 `onclick` 등에서 `document.write()`를 호출하면 **기존 DOM 트리가 통째로 지워지고** 새로 쓰인다 (예제 8-9).
- **동적 생성·삽입·삭제** `[강의 강조]`:
  ```javascript
  let newDIV = document.createElement("div");   // 1. 생성
  newDIV.innerHTML = "새로 생성된 DIV";
  newDIV.setAttribute("id", "myDiv");
  newDIV.style.backgroundColor = "yellow";
  newDIV.onclick = function() {
    this.parentElement.removeChild(this);       // 3. 부모로부터 자신 삭제
  };
  parent.appendChild(newDIV);                   // 2. 마지막 자식으로 삽입 (특정 앞: insertBefore)
  ```
- **8장 실습문제 2 (`addAnswer`) 핵심 풀이**:
  ```javascript
  function addAnswer(obj, text) {
    let p = document.createElement("p");
    p.innerHTML = text;
    p.onclick = function() { this.parentElement.removeChild(this); };
    obj.parentElement.appendChild(p);
  }
  ```

### 8.3 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac8-03.html` (`<style>` 초기 스타일 읽기 — `window.getComputedStyle`)** `[함정 주의]`:
  ```javascript
  function show() {
    let objArray = document.getElementsByTagName("span");
    for (let i = 0; i < objArray.length; i++) {
      let obj = objArray[i];
      let style = window.getComputedStyle(obj);
      let v = style.getPropertyValue("visibility"); // <style>에 지정된 "hidden"을 정확히 읽음!
      obj.style.visibility = (v == "hidden") ? "visible" : "hidden";
    }
  }
  ```
  - **핵심 이유**: `<style> span { visibility: hidden; } </style>`처럼 CSS 규칙으로 지정된 값은 초기 상태에서 `obj.style.visibility`가 빈 문자열 `""`을 반환한다! 따라서 계산된 최종 스타일을 읽으려면 **`window.getComputedStyle(obj).getPropertyValue("visibility")`**를 사용해야 첫 클릭부터 정확히 토글된다.
- **`prac8-05.html` (클릭 시 카드 덱 `z-index` 순환)**:
  ```javascript
  function shuffle() {
    for (let i = 0; i < imgArray.length; i++) {
      imgArray[i].style.zIndex++;
      imgArray[i].style.zIndex %= imgArray.length; // 0→1→2→3→0 순환 (4장 기준)
    }
  }
  ```
- **`prac8-07-1.html` vs `prac8-07-2.html` (`transform: rotate()` 누적 회전)**:
  ```javascript
  // prac8-07-1 (1회만 90도 회전하고 이후 클릭 무반응): obj.style.transform = "rotate(90deg)";
  // prac8-07-2 (클릭할 때마다 90°→180°→270°→0° 계속 회전):
  let n = 90;
  function rotate(obj) {
    obj.style.transform = "rotate(" + n + "deg)";
    n += 90; n %= 360;
  }
  ```
- **`prac8-09.html` (`<ol>` 클릭 시 `<li>` 동적 추가)**: `document.createElement("li")` → `liObj.innerHTML = text` → `parent.appendChild(liObj)` (`text == null || text == ""`이면 추가 중단).
- `[함정 주의]` (`연습문제08`): `window.getElementById()`(X) → `document.getElementById()`(O), `obj.style.backgroundcolor`(X) → `obj.style.backgroundColor`(O).

---

## 9장. 이벤트 기초 및 활용 (+ 9장 실습문제)

### 9.1 이벤트 리스너 등록 3법 + 익명함수
1. **HTML 태그 속성**: `<p onmouseover="this.style.backgroundColor='orchid'">`
2. **DOM 프로퍼티**: `p.onmouseover = over;` (`[함정 주의]` `p.onmouseover = over();`처럼 괄호를 붙이면 즉시 호출되므로 **오류**! 함수 이름만 등록)
3. **`addEventListener()`**: `p.addEventListener("mouseover", over);` (`on` 접두어를 떼고 이벤트 이름만 전달! 동일 이벤트에 여러 리스너 등록 가능)
4. **익명 함수**: `p.onmouseover = function() { this.style.backgroundColor = "orchid"; };`

### 9.2 이벤트 객체와 디폴트 행동 취소
- **이벤트 객체 전달**: 이름/익명 함수의 **첫 번째 매개변수 `e`**, HTML 태그 속성에서는 예약 이름 **`event`** (`onclick="f(event)"`).
- **공통 멤버**: `e.type`(이벤트 종류), **`e.target`**(이벤트를 유발한 최초 DOM 객체), **`e.currentTarget`**(현재 리스너 실행 중인 DOM 객체), `e.defaultPrevented`, **`e.preventDefault()`**.
- **디폴트 행동 취소 2법** (`e.cancelable === true`일 때만 가능):
  1. `onclick="return false"` (또는 `return query()`)
  2. `e.preventDefault();`
  - 우클릭 메뉴 금지: `document.oncontextmenu = function() { return false; };`.

### 9.3 이벤트 흐름 (캡처링 & 버블링) `[강의 강조]`
- **흐름 순서**: `window` → `document` → `html` → `body` → … → **타겟** *(캡처 단계)* → … → `body` → `document` → `window` *(버블 단계)*.
- **등록 구분**: `addEventListener("click", fn, true)` = **캡처 리스너**, `false` 또는 생략 = **버블 리스너**. (`obj.onclick` 등 나머지 방식은 모두 **버블 리스너**!)
- **흐름 중단**: `e.stopPropagation();`.

### 9.4 마우스·로딩·폼·키 이벤트
- **마우스 좌표 4쌍** (`e` 프로퍼티):
  - `offsetX, offsetY`: **타겟 객체** 내 좌표 (캔버스 드래깅에 필수!)
  - `clientX, clientY`: **브라우저 문서 출력 영역** 내 좌표
  - `screenX, screenY`: **모니터 스크린** 기준 좌표
  - `x, y`: 타겟의 부모 기준 좌표
- **`onmouseover`/`onmouseout`**(자식 포함 버블링) vs **`onmouseenter`/`onmouseleave`**(버블링 없음).
- **`onwheel`**: 교재 기준 `e.wheelDelta` > 0 (`+120`) 위쪽 굴림, < 0 (`-120`) 아래쪽 굴림.
- **이미지 `onload` & `new Image()`**: `img.src = "banana.png"` 직후에는 로딩 미완료로 `img.width`가 `0`이 될 수 있으므로 **반드시 `img.onload` 리스너를 먼저 등록한 뒤 `img.src`를 설정**한다!
- **포커스 & 폼 요소**:
  - `onfocus`(포커스 획득) / `onblur`(포커스 상실) / `obj.focus()`.
  - 라디오 버튼: `document.getElementsByName("city")` 순회 후 `.checked == true`인 요소의 `.value` 확인.
  - 체크박스: `cBox.checked` 확인 후 `parseInt(cBox.value)` 가감.
  - `<select>`: `onchange` 이벤트 + `sel.options[sel.selectedIndex].value`.
  - `<form onsubmit="return false" onreset="return false">`: `onsubmit`/`onreset`은 버튼이 아니라 **`<form>` 태그**에 등록!
- **키 이벤트**: `onkeydown`(모든 키), `onkeypress`(문자키·Enter·Space·Esc만), `onkeyup`(키 놓을 때). 이벤트 객체 **`e.key`**(예: `"Enter"`, `"a"`), **`e.code`**(물리 키 코드 예: `"KeyA"`).

### 9.5 9장 실습문제 1~3 의도 및 핵심 풀이 `[강의 강조]`
- **실습문제 1 (브라우저 포커스 배경색 변경 — `window.onblur` / `window.onfocus`)**:
  - 의도: 브라우저 바깥 클릭 시 `window`가 포커스를 잃어 `blur` 발생 → 배경 `lightgray`, 다시 클릭해 `focus` 획득 시 `white`.
  ```javascript
  window.onblur  = function() { document.body.style.backgroundColor = "lightgray"; };
  window.onfocus = function() { document.body.style.backgroundColor = "white"; };
  ```
- **실습문제 2 (Enter 키 계산기 — `onkeydown` + `e.key == "Enter"` + `eval`)**:
  - 의도: 예제 9-9를 개선해 버튼 대신 수식 입력창에서 `<Enter>`를 누르면 즉시 계산.
  ```html
  식 <input type="text" id="exp" onkeydown="calc(event)"><br>
  값 <input type="text" id="result">
  <script>
  function calc(e) {
    if (e.key == "Enter") {
      let exp = document.getElementById("exp");
      document.getElementById("result").value = eval(exp.value);
    }
  }
  </script>
  ```
- **실습문제 3 (마우스 휠 이미지 5% 축소/확대 — `onwheel` + `e.wheelDelta`)**:
  - 의도: 이미지 위에서 휠을 위로 굴리면(`wheelDelta > 0`) 5% 축소(`* 0.95`), 아래로 굴리면(`wheelDelta < 0`) 5% 확대(`* 1.05`).
  ```html
  <img src="media/tulips.png" width="280" height="210" onwheel="wheel(event, this)">
  <script>
  function wheel(e, obj) {
    if (e.wheelDelta < 0) {       // 아래로 굴림 → 5% 확대
      obj.width  *= 1.05;
      obj.height *= 1.05;
    } else if (e.wheelDelta > 0) { // 위로 굴림 → 5% 축소
      obj.width  *= 0.95;
      obj.height *= 0.95;
    }
  }
  </script>
  ```

### 9.6 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac9-05.html` (더블클릭 랜덤 배경색)**:
  ```javascript
  // <body ondblclick="randomBackground()">
  function randomBackground() {
    let r = Math.floor(Math.random() * 256); // 0~255 정수
    let g = Math.floor(Math.random() * 256);
    let b = Math.floor(Math.random() * 256);
    document.body.style.backgroundColor = "rgb(" + r + "," + g + "," + b + ")";
  }
  ```
- **`prac9-07.html` (`window` 이벤트 위임 & `e.target.tagName` 대문자 주의)** `[함정 주의]`:
  ```javascript
  window.onmouseover = function(e) {
    if (e.target.tagName.toLowerCase() != "span") return; // DOM의 tagName은 대문자 "SPAN"!
    e.target.style.textDecoration = "underline";
  };
  window.onmouseout = function(e) {
    if (e.target.tagName.toLowerCase() != "span") return;
    e.target.style.textDecoration = "none";
  };
  ```
  - **핵심 포인트**: 모든 `<span>`에 일일이 리스너를 붙이지 않고 `window`에 1개만 등록한 뒤 버블링으로 올라온 `e.target.tagName`을 검사한다. HTML DOM에서 `tagName`은 항상 대문자(`"SPAN"`)이므로 `.toLowerCase() != "span"` 또는 `!= "SPAN"`으로 비교해야 한다!
- **`prac9-09.html` (마우스 위치에 설명 툴팁 `<div>` 띄우기)**:
  - `<div id="commentDiv" style="position:absolute"></div>`에 대해 `mouseover` 시 `commentDiv.style.left = e.clientX + "px"; commentDiv.style.top = e.clientY + "px"; commentDiv.style.visibility = "visible";`, `mouseout` 시 `"hidden"` 처리.
- `[함정 주의]` (`연습문제09` 7번·9번):
  - `window.addEventListener("click", function(e) { e.stopPropagation(); }, true);`를 등록하면 **캡처링의 첫 단계(`window`)에서 모든 클릭 이벤트 전파가 차단**되어 페이지 내 어떤 요소의 `onclick`도 실행되지 않는다!
  - `p`에 캡처 리스너(`true`), 자식 `strong`에 `strong.onclick`(버블)을 등록하고 `strong`을 클릭하면 **부모 `p`(캡처)가 먼저**, `strong`(타겟/버블)이 나중에 실행된다.

---

## 10장. 윈도우와 브라우저 관련 객체 (BOM) (+ 10장 실습문제)

### 10.1 BOM 개요와 `window` 객체
- **BOM(Browser Object Model)**: 브라우저 제어용 비표준 객체 계층 — 최상위 **`window`** 아래 `navigator`, `history`, `location`, `screen`, 그리고 DOM 루트 `document`.
- **`window` 생성 3경우**: ① 새 웹 페이지 로드, ② `<iframe>` 태그당 1개, ③ `window.open()` 호출. (`window`, `window.self`, `self`로 접근).
- **`window.open(URL, sWindowName, sFeatures)`** `[강의 강조]`:
  - 이름이 `""` 또는 `"_blank"`이면 호출할 때마다 **매번 새 창** 생성.
  - **`"myWin"`처럼 고정된 윈도우 이름**을 지정하면, 이미 열린 `myWin` 창이 있을 때 새 창을 열지 않고 **기존 창을 공유(재사용)**한다!
  - 닫기: `win.close()` (자신이 연 창은 닫기 허용, `win == null || win.closed`로 닫힘 여부 검사).
- **위치·크기·스크롤·프린트**:
  - 상대 이동/크기: `moveBy(dx, dy)`, `resizeBy(dw, dh)`, `scrollBy(dx, dy)` (`scrollBy(0, 10)`은 스크롤바 다운 → 페이지는 위로 10px 이동!).
  - 절대 이동/크기: `moveTo(x, y)`, `resizeTo(w, h)`, `scrollTo(x, y)`.
  - 프린트: `window.print()`, 인쇄 직전 `window.onbeforeprint`, 인쇄 직후 `window.onafterprint` (숨긴 로고를 인쇄 시에만 `display: block` 출력).

### 10.2 타이머와 4대 BOM 객체 (`location`, `navigator`, `screen`, `history`)
- **타이머 2쌍** `[강의 강조]`:
  - 1회 실행: `let id = setTimeout(codeOrFn, ms);` / 해제: `clearTimeout(id);`
  - 주기 반복: `let id = setInterval(codeOrFn, ms);` / 해제: `clearInterval(id);`
- **`location` (URL 관리)**:
  - URL 분해 프로퍼티: `href`(전체), `protocol`, `hostname`, `port`, `host`(`hostname:port`), `pathname`, `search`(`?query=...`), `hash`(`#label1`).
  - 이동: `window.location = url`, `location.href = url`, `location.assign(url)`, `location.replace(url)`.
- **`navigator`**: 브라우저 정보 (`userAgent`, `appName`, `platform`, `language`, `onLine`, `cookieEnabled`, `plugins`).
- **`screen`**: 모니터 화면 정보 (`width`, `height`, 작업표시줄 제외 `availWidth`, `availHeight`, `colorDepth`, `pixelDepth`).
- **`history`**: 방문 기록 이동 — `history.back()` (`go(-1)`), `history.forward()` (`go(1)`).

### 10.3 10장 실습문제 1~3 의도 및 핵심 풀이 `[강의 강조]`
- **실습문제 1 (옵션 선택 시 단일 새 윈도우 공유 — `window.open` + `select.onchange`)**:
  - 의도: `<select>`에서 사이트를 고를 때마다 새 창을 여러 개 띄우지 않고, 동일한 윈도우 이름(`"myWin"`)으로 하나의 창만 공유.
  ```html
  <select id="site" onchange="load()">
    <option value="http://www.naver.com">네이버</option>
    <option value="http://www.google.com">구글</option>
  </select>
  <script>
  function load() {
    let sel = document.getElementById("site");
    let url = sel.options[sel.selectedIndex].value;
    window.open(url, "myWin", "width=500,height=400"); // 같은 이름 "myWin"으로 창 공유!
  }
  </script>
  ```
- **실습문제 2 (`<div>` 디지털 시계 클릭 토글 — `setInterval` / `clearInterval`)**:
  - 의도: `1000ms`마다 `new Date().toLocaleTimeString()` 갱신, 시계 클릭 시 `clearInterval`로 일시정지(`color = "gray"`), 재클릭 시 다시 `setInterval`로 현재 시각부터 재개.
  ```javascript
  let clock = document.getElementById("clock");
  let timerID = setInterval(showTime, 1000);
  function showTime() { clock.innerHTML = new Date().toLocaleTimeString(); }
  clock.onclick = function() {
    if (timerID != null) {
      clearInterval(timerID); timerID = null;
      clock.style.color = "gray";
    } else {
      showTime();
      timerID = setInterval(showTime, 1000);
      clock.style.color = "black";
    }
  };
  ```
- **실습문제 3 (저해상도 경고창 — `onload` + `screen.width`/`height`)**:
  - 의도: 페이지 로드 직후 스크린 해상도가 `1280*1024`보다 작으면 경고창 출력.
  ```javascript
  window.onload = function() {
    if (screen.width < 1280 || screen.height < 1024) {
      alert("스크린 해상도가 낮습니다!");
    }
  };
  ```

### 10.4 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac10-01.html` (빈 새 창에 동적 HTML 쓰기)**:
  ```javascript
  function printWelcome() {
    let newWin = window.open("", "", "width=200,height=80");
    newWin.document.write("접속 감사합니다!");
    newWin.document.close(); // 쓰기 종료 후 출력 확정!
  }
  ```
- **`prac10-03-1.html` vs `prac10-03-2.html` (`window.open` 창 이름 비교)**:
  - `prac10-03-1`: `window.open(site, "", "...")` → 두 번째 인자가 빈 문자열 `""`이므로 옵션을 바꿀 때마다 **매번 새 창** 생성.
  - `prac10-03-2`: `window.open(site, "myWin", "...")` → 고정 이름 `"myWin"`을 지정해 **단 하나의 새 창만 공유**.
- **`prac10-05.html` (`setTimeout` 재귀 디지털 시계)**:
  ```javascript
  function timeout(obj) {
    obj.innerHTML = new Date().toLocaleTimeString();
    setTimeout("timeout(clock)", 1000); // 1초마다 자기 자신을 다시 예약
  }
  ```
- **`prac10-07-1/2.html` (자동 산수 퀴즈 채점 & 오답 취소선)**:
  - `document.getElementsByClassName("question")` / `"answer"`로 문제·답안 컬렉션 순회 → `Math.floor(eval(question))`으로 정수 정답 계산 → 오답 또는 빈칸/`isNaN`이면 `qArray[i].style.textDecoration = "line-through"`, 정답이면 `"none"`으로 복원!
  - 나눗셈 0으로 나누기 방지: `let number2 = Math.floor(Math.random() * 20) + 1;` (`1~20` 범위).
- `[함정 주의]` (`연습문제10`): `window.location.reload("http://...")`(X — `reload()`는 URL 인자를 받지 않음), `window.go(0)`(X — `history.go(0)`이 정답!).

---

## 11장. HTML5 캔버스 그래픽 (+ 11장 실습문제)

### 11.1 `<canvas>`와 2D 컨텍스트·경로(Path)
- **준비 2단계**:
  ```javascript
  let canvas = document.getElementById("myCanvas");
  let context = canvas.getContext("2d"); // 반드시 "2d" 소문자!
  ```
- **좌표계**: 좌측 상단이 `(0, 0)`, 오른쪽이 `+X`, 아래쪽이 `+Y` (픽셀 단위).
- **경로 기반 그리기 3단계** `[강의 강조]`:
  1. `context.beginPath()` (새 빈 경로 시작 — 안 호출하면 이전 경로가 새 스타일로 덧그려짐 `[함정 주의]`!)
  2. 경로에 도형 추가: `moveTo(x, y)`, `lineTo(x, y)`, `rect(x, y, w, h)`, `arc(...)`, `closePath()`(끝점→시작점 자동 연결)
  3. 캔버스에 출력: `context.stroke()`(외곽선) / `context.fill()`(내부 채우기)
- **경로 없이 즉시 그리기/지우기**:
  - `strokeRect(x, y, w, h)` (외곽선 사각형 즉시 출력)
  - `fillRect(x, y, w, h)` (채운 사각형 즉시 출력)
  - `clearRect(0, 0, canvas.width, canvas.height)` (영역 지우기 — **경로는 안 지워지므로 `beginPath()`도 함께 호출!** `[함정 주의]`)

### 11.2 원호(`arc`)·스타일·텍스트·이미지·드래깅
- **`arc(x, y, radius, startAngle, endAngle, anticlockwise)`** `[강의 강조]`:
  - **0 라디안 = 3시 방향**, 시계방향으로 증가: `90° = Math.PI/2` (6시), `180° = Math.PI` (9시), `270° = 1.5*Math.PI` (12시), `360° = 2*Math.PI`.
  - 각도→라디안 변환: `r = n * Math.PI / 180`.
  - `anticlockwise`: `true` = 반시계방향, `false` = 시계방향 (**디폴트는 `false` 시계방향** — 슬라이드 p.13 본문·HTML5 표준 기준; p.15 하단 각주의 "생략되면 true"는 오타이므로 주의!).
- **스타일 프로퍼티**: `strokeStyle`, `fillStyle`, `lineWidth`, `font` (예: `"italic 50px forte"`), `textAlign` (`left`/`center`/`right`).
- **텍스트 그리기**: `strokeText(str, x, y)` (외곽선), `fillText(str, x, y)` (채우기) — 경로에 넣지 않고 즉시 출력!
- **이미지 그리기 (`drawImage`)**: 반드시 `img.onload` 콜백 안에서 호출!
  - 원본 크기: `context.drawImage(img, x, y)`
  - 크기 지정: `context.drawImage(img, x, y, w, h)`
  - 캔버스 꽉 채우기: `context.drawImage(img, 0, 0, canvas.width, canvas.height)`
- **마우스 드래깅 자유 곡선 (예제 11-11)**:
  - `mousedown`: `startX = e.offsetX; startY = e.offsetY; dragging = true;`
  - `mousemove`: `if (!dragging) return;` → `beginPath()` → `moveTo(startX, startY)` → `lineTo(e.offsetX, e.offsetY)` → `stroke()` → `startX = curX; startY = curY;`
  - `mouseup` & `mouseout`: `dragging = false;`.

### 11.3 11장 실습문제 1~3 핵심 풀이
- **실습문제 1 (사진 위에 이름 출력)**: `img.onload` 안에서 `context.drawImage(img, ...)`를 먼저 그린 뒤 `context.font`, `fillStyle`/`strokeStyle`, `fillText()`/`strokeText()`를 호출해 사진 위에 글자가 겹쳐 보이게 작성.
- **실습문제 2 (폼으로 사각형 그리기/지우기)**: 폼에서 `x`, `y`, `width`, `height`, `lineWidth`, `strokeStyle(<input type="color">)` 값을 `parseInt()`로 읽어 `context.strokeRect(x, y, w, h)` 호출, 지우기 버튼은 `context.clearRect(0, 0, canvas.width, canvas.height)`.
- **실습문제 3 (선 굵기·색 선택 자유 드래깅)**: 예제 11-11에 `<input type="number">`와 `<input type="color">`의 `onchange` 리스너를 연결해 `context.lineWidth`와 `context.strokeStyle`을 동적 갱신.

### 11.4 대표 교재 실습 예제 코드 & 실행 포인트
- **`prac11-01.html` & `prac11-03.html` (`drawCircle` 함수화 & 오륜기 5원)**:
  ```javascript
  function drawCircle(ctx, x, y, radius, color) {
    ctx.beginPath();                        // 원마다 새 경로 시작 필수!
    ctx.arc(x, y, radius, 0, 2 * Math.PI);  // 0~2π = 완전한 원
    ctx.lineWidth = 3;
    ctx.strokeStyle = color;
    ctx.stroke();
  }
  ```
  - **핵심 포인트**: 오륜기 5개 원을 그릴 때 `beginPath()`를 생략하면 앞선 원과 다음 원이 직선으로 연결되고 이전 원의 색까지 새 `strokeStyle`로 덮어써진다.
- **`prac11-05.html` (폼 기반 `rect()` + `clearRect()`)**:
  - `context.beginPath(); context.rect(x, y, width, height); context.stroke();`로 경로 사각형을 그리고, 지우기 버튼은 `context.clearRect(0, 0, canvas.width, canvas.height);` 호출. (`연습문제11` 5번: `rect()`는 경로에 추가만 하고 `stroke()`/`fill()` 시 그려지며, `strokeRect()`는 경로를 거치지 않고 즉시 출력!).
- **`prac11-07.html` (러버밴드 직선 미리보기 드래깅)** `[강의 강조]`:
  ```javascript
  function move(e) {
    if (!dragging) return;
    context.clearRect(0, 0, canvas.width, canvas.height); // 직전 미리보기 선을 지우고
    draw(e.offsetX, e.offsetY);                           // 시작점(startX,startY)→현재 커서까지 새 직선 1개만 그림!
  }
  ```
  - **실행 결과**: 자유 곡선(`예제 11-11`)과 달리 `startX, startY`를 갱신하지 않고 매 `mousemove`마다 `clearRect()` 후 `moveTo(startX, startY) → lineTo(curX, curY)`를 그려 직선이 고무줄처럼 따라온다.
- **`prac11-09.html` (클릭 없는 자유 그리기 & 실시간 선 설정)**:
  - `mouseenter`(`inbound = true`, 시작점 갱신), `mousemove`(이전 좌표→현재 좌표 선 연결), `mouseleave`(`inbound = false`) 조합 + `<input type="number" onchange="context.lineWidth=this.value">` / `<input type="color" onchange="context.strokeStyle=this.value">`.

---

## 부록 (12~13장 & 웹프로그래밍 응용과제 요약)

### 12장. HTTP와 쿠키, 웹 스토리지
- **HTTP 무상태성(Stateless)과 쿠키(Cookie)**:
  - HTTP는 이전 요청을 기억하지 못하는 무상태 프로토콜(HTTP/1.1은 Persistent Connection 지원).
  - **쿠키**: 서버가 응답 헤더 `Set-Cookie:`로 보내 브라우저에 저장하는 **4KB 이하** 데이터. 매 HTTP 요청마다 자동 전송되어 불필요한 트래픽 발생 + 모든 윈도우 공유. JS는 `document.cookie`로 접근(웹 서버 로드 환경에서 동작).
- **웹 스토리지 (`sessionStorage` vs `localStorage`)** `[강의 강조]`:
  | 구분 | `sessionStorage` | `localStorage` |
  | :--- | :--- | :--- |
  | **생성 단위** | 윈도우(탭) + 웹사이트 세션마다 별도 생성 | 웹사이트(오리진)당 1개 |
  | **공유 범위** | 같은 탭의 같은 사이트 페이지끼리만 공유 (탭 간 비공유) | 같은 사이트의 모든 윈도우/탭 공유 |
  | **생명 주기** | 윈도우/탭 닫으면 소멸 | 브라우저 종료·재부팅 후에도 영구 유지 |
  - 공통 규칙: **문자열 `(키, 값)`** 저장, 키 중복 불가, 대소문자 구분.
  - 메서드: `setItem(k, v)`, `getItem(k)`(없으면 `null`), `removeItem(k)`, `clear()`, `key(i)`, 프로퍼티 `length`.
  - **`storage` 이벤트**: 로컬스토리지 변경 시 **변경한 창을 제외한 다른 모든 창**의 `window`에 `StorageEvent`(`key`, `oldValue`, `newValue`, `storageArea`, `url`) 전달!
- **대표 교재 실습 예제 코드 (`practice12`)**:
  - **`prac12-01-store/search.html` (`sessionStorage` 저장·검색)**: `sessionStorage.setItem(name, sid)`로 저장하고 같은 창의 다른 페이지에서 `let sid = sessionStorage.getItem(name); if (sid == null) alert("없습니다.");`로 조회.
  - **`prac12-03-store/view.html` (`localStorage` 포스트잇 전체 출력)**:
    ```javascript
    for (let i = 0; i < localStorage.length; i++) {
      let key = localStorage.key(i);          // i번째 키 이름 조회
      let val = localStorage.getItem(key);    // 해당 키의 값 조회
      document.write("<tr><th>" + key + "</th><td>" + val + "</td></tr>");
    }
    ```
  - **`prac12-05-form/view.html` (`storage` 이벤트 타 창 동기화)**: `form` 창에서 `<select onchange="store('city', this)">`로 `localStorage.setItem(key, val)` 실행 시, 열려 있는 `view` 창에 등록된 `window.addEventListener("storage", storageEventListener, false)`가 자동 호출되어 화면을 즉시 갱신한다.
  - `[함정 주의]` (`연습문제12`): HTTP 정상 응답 코드 = `200`; 쿠키는 개당 4KB 제한이므로 동영상 파일 저장 불가.

### 13장. 오디오/비디오 제어, 위치정보서비스, 웹 워커
- **오디오/비디오 JS 제어**:
  - `play()`, `pause()`, 처음부터 다시 재생은 `load()` 후 `play()`.
  - `volume`(0.0~1.0), `muted`(boolean 토글).
  - 비디오 원본 해상도는 `onloadedmetadata` 이벤트 발생 후에야 `video.videoWidth`, `video.videoHeight`를 정확히 읽을 수 있음!
  - `onended`: 재생 완료 시 발생 (**`loop` 속성이 있으면 `ended` 이벤트 발생 안 함!** `[함정 주의]`).
- **위치정보서비스 (`navigator.geolocation`)**:
  - 보안상 `localhost`, 로컬 파일, `https`에서만 제공.
  - 1회 조회: `navigator.geolocation.getCurrentPosition(success)` → 콜백에서 `position.coords.latitude`(위도), `longitude`(경도), `accuracy`(정확도).
  - 반복 추적: `let watchID = navigator.geolocation.watchPosition(changed, null, options)` / 중단: `navigator.geolocation.clearWatch(watchID)`.
- **웹 워커 (`Web Workers`)**:
  - 긴 계산을 백그라운드에서 실행하는 별도 `.js` 파일 (동일 도메인 + 웹 서버 필요; **UI/DOM/`window`/`document` 접근 불가!**).
  - 생성: `let w = new Worker("add.js");`, 송신: `postMessage(data)`, 수신: `onmessage = function(e) { e.data }`, 종료: 워커 내부 `close()` / 메인에서 강제 종료 `w.terminate()`.
- **대표 교재 실습 예제 코드 (`practice13`)**:
  - **`prac13-01.html` (`<video><source>` 중첩 구조의 `src` 탐색 & 음량 클램핑)** `[함정 주의]`:
    ```javascript
    // <video id="video"><source src="media/bear.mp4" type="video/mp4"></video>
    // video.src는 빈 문자열이므로 자식 <source> 노드를 직접 순회해야 함!
    function getSource(v) {
      let child = v.firstElementChild;
      for (let i = 0; i < v.childElementCount; i++) {
        if (child.tagName == "SOURCE") return child.src;
        child = child.nextElementSibling;
      }
      return "";
    }
    // 음량 0.0~1.0 범위 초과 예외 방지:
    if (video.volume <= 0.1) video.volume = 0; else video.volume -= 0.1;
    if (video.volume >= 0.9) video.volume = 1.0; else video.volume += 0.1;
    ```
  - **`prac13-03.html` (`onended` 재재생 확인)**: `audio.onended = function(e) { if (confirm("다시할까요?")) audio.play(); };`
  - **`prac13-05.html` & `prac13-05-decideGrade.js` (웹 워커 학점 판정)**:
    ```javascript
    // 메인(prac13-05.html): worker = new Worker("prac13-05-decideGrade.js");
    // worker.postMessage(score);  worker.onmessage = function(e) { msgArea.innerHTML += "=" + e.data; };

    // 워커(prac13-05-decideGrade.js):
    onmessage = function(e) {
      let grade = "F", score = parseInt(e.data);
      switch (Math.floor(score / 10)) {
        case 10: case 9: grade = "A"; break;
        case 8: grade = "B"; break;
        case 7: grade = "C"; break;
        case 6: grade = "D"; break;
      }
      postMessage(grade);
    };
    ```

### 웹프로그래밍 응용과제 2종 핵심 포인트
1. **그림판 웹 페이지**: HTML/CSS/JS 3파일 분리 + `<canvas>` 마우스 드래깅 선 그리기 + 실시간 포인터 좌표 출력(`offsetX, offsetY`) + 16색 팔레트 & `<input type="color">` + 선 굵기 선택.
2. **숨어있는 강아지 찾기 게임**: 24개 달걀 중 8개 강아지 위치 `10초` 공개(`setTimeout`/`setInterval` + 마지막 5초 똑딱 효과음) → `20초` 제한시간 내 `onclick`으로 탐색 + 배경음·정답음·오답음·승리 팡파레(`<audio>` 제어).
