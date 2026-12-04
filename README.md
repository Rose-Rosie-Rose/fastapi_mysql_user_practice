# FastAPI MySQL User CRUD

FastAPI와 MySQL로 회원 관리 기능을 만드는 실습 프로젝트입니다.
코드를 설정, DB 연결, 데이터 검증, 서비스 로직, 라우터로 분리하여 작성하였습니다.

## 실습 내용

- 회원 등록, 목록·상세 조회, 비밀번호 변경, 회원 탈퇴
- Pydantic을 이용한 요청 데이터 검증과 bcrypt를 이용한 비밀번호 해싱
- `Depends(get_db)`를 이용한 요청별 MySQL 연결 관리
- `APIRouter`로 JSON API와 Jinja2 HTML 페이지 분리

## 실행

프로젝트 폴더에서 다음 명령을 실행합니다.

    python -m pip install -r requirements.txt
    python -m uvicorn main:app --reload

MySQL 접속 설정은 `DB_HOST`, `DB_PORT`, `DB_USER`, `DB_PASSWORD`,
`DB_NAME` 환경 변수로 지정합니다.


##  📁 폴더 구조

```
    v2/
    ├── main.py                 ← 앱 생성 + 라우터 등록 (지금 이 파일)
    ├── app/
    │   ├── __init__.py         ← 비어 있어도 됨 (app 폴더를 패키지로 인식)
    │   ├── config.py           ← ① DB 접속 정보
    │   ├── database.py         ← ② DB 연결, get_db 의존성, 테이블 생성
    │   ├── schemas.py          ← ③ Pydantic 모델
    │   ├── security.py         ← ④ bcrypt
    │   ├── crud.py             ← ⑤ SQL 함수 (conn을 매개변수로 받음!)
    │   ├── services.py         ← ⑥ 업무 규칙
    │   └── routers/
    │       ├── __init__.py
    │       ├── api_users.py    ← ⑦ JSON API (APIRouter)
    │       └── pages.py        ← ⑧ HTML 화면 (APIRouter)
    └── templates/              ← v1과 동일 (완성본)
```

## 프로젝트 설계

- **역할별 모듈 분리**  
  DB 연결, SQL 쿼리, 요청 데이터 검증, 비밀번호 해싱을 각각 별도 모듈에
  두고 필요한 곳에서 가져와 사용합니다.

- **요청별 DB 연결 관리**  
  라우터는 `Depends(get_db)`로 MySQL 연결을 받습니다.
  `get_db`는 요청에 연결을 제공하고 처리가 끝나면 닫습니다.

- **JSON API와 HTML 화면 분리**  
  회원 관리 API는 `api_users.py`, Jinja2 화면은 `pages.py`에 둡니다.
  각 모듈은 `APIRouter`로 라우트를 정의하고, `main.py`에서 등록하는 구조입니다.