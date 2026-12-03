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
from .services import similarity_service

app = FastAPI(title="MathDB API")


@app.on_event("startup")
def _warm_similarity_index() -> None:
    # 유사문항 인덱스를 백그라운드로 미리 받아 로드 — 첫 클릭이 느려지는
    # 문제를 서버 기동 중에 끝내둔다(similarity_service.py warm_async() 참고).
    # 2026-12-03에 이 워밍업이 로그인까지 포함해 전체를 죽인 적이 있어
    # 잠시 꺼뒀었는데, embeddings를 float16으로 절반 줄이고 meta.jsonl
    # 로딩도 스트리밍으로 바꿔 로드 피크 메모리를 451MB→229MB로 줄인 뒤
    # 다시 켠다.
    similarity_service.warm_async()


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
