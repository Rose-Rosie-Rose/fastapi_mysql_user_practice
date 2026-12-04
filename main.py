from contextlib import asynccontextmanager

from fastapi import FastAPI

# TODO 9-1: ⑦⑧을 완성한 뒤 아래 import 주석을 해제하세요.
# from app.database import init_db
# from app.routers import api_users, pages


@asynccontextmanager
async def lifespan(app: FastAPI):
    # TODO 9-2: init_db() 호출 (서버 시작 시 DB·테이블 생성)
    yield


app = FastAPI(title="회원 관리 v2", lifespan=lifespan)

# TODO 9-3: 라우터 등록
#   app.include_router(api_users.router)
#   app.include_router(pages.router)
