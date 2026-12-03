from __future__ import annotations

# legacy_bridge 는 다른 어떤 backend 모듈보다 먼저 import 되어야 한다
# (app/ 을 sys.path 에 넣어 기존 Streamlit 모듈을 import 가능하게 함).
from . import legacy_bridge  # noqa: F401
from .config import CORS_ORIGINS

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

import main as legacy_main  # type: ignore  (IMAGE_DIR 재사용 — 로컬 이미지 폴백용)

from .routers import (
    admin, audit, auth, classes, clinic, exam, kakao, meta, questions, students,
    tests,
)
app = FastAPI(title="MathDB API")

# 유사문항 인덱스(임베딩 287MB+메타 48MB) 서버기동 워밍업은 임시로 끈다.
# R2 자동 다운로드(similarity_service._download_index)를 추가한 직후
# 운영 Render에서 로그인까지 포함해 전체가 다시 죽는 걸 확인함(2026-12-03)
# — 이 인덱스를 메모리에 올리는 것 자체가 Render 메모리 한도를 넘는 것으로
# 보임. 인덱스 경량화(embeddings dtype 축소 등) 또는 플랜 업그레이드 전까지
# 유사문항 기능은 꺼둔 상태로 두고, 나머지 기능(로그인·검색 등)부터 안정화.


app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if legacy_main.IMAGE_DIR.exists():
    app.mount(
        "/static/images",
        StaticFiles(directory=str(legacy_main.IMAGE_DIR)),
        name="images",
    )

if students.TEMPLATES_DIR.exists():
    app.mount(
        "/static/student_templates",
        StaticFiles(directory=str(students.TEMPLATES_DIR)),
        name="student_templates",
    )

app.include_router(meta.router)
app.include_router(questions.router)
app.include_router(auth.router)
app.include_router(exam.router)
app.include_router(students.router)
app.include_router(clinic.router)
app.include_router(classes.router)
app.include_router(tests.router)
app.include_router(admin.router)
app.include_router(kakao.router)
app.include_router(audit.router)


@app.get("/api/ping")
def ping():
    return {"ok": True}
