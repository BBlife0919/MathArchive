#!/usr/bin/env node
/**
 * stdin 으로 JSONL { "id": <any>, "latex": "...", "display": bool } 을 한 줄씩 받아,
 * 프론트(rehype-katex, 옵션 커스텀 없음 — frontend/src/components/content/QuestionContent.tsx)와
 * 똑같은 기본 옵션(katex.renderToString(latex, {displayMode, throwOnError: true}))으로
 * 실제 렌더를 시도하고, 성공/실패를 stdout 에 JSONL { "id", "ok", "error"? } 로 돌려준다.
 *
 * katex 모듈은 scripts/node_modules 에서 해석한다(scripts/package.json 에
 * frontend/package.json 의 katex@^0.18.1 과 동일 버전으로 고정해둠 — 배포
 * 컨테이너의 .dockerignore 가 frontend/node_modules 는 제외해서 scripts/ 밑에
 * 따로 설치한다, backend/Dockerfile 참고).
 */
"use strict";

const path = require("path");
const readline = require("readline");

const katex = require(path.join(__dirname, "node_modules", "katex"));

const rl = readline.createInterface({ input: process.stdin, terminal: false });

rl.on("line", (line) => {
  line = line.trim();
  if (!line) return;
  let req;
  try {
    req = JSON.parse(line);
  } catch (e) {
    process.stdout.write(JSON.stringify({ id: null, ok: false, error: `bad json: ${e.message}` }) + "\n");
    return;
  }
  try {
    katex.renderToString(req.latex, { displayMode: !!req.display, throwOnError: true });
    process.stdout.write(JSON.stringify({ id: req.id, ok: true }) + "\n");
  } catch (e) {
    process.stdout.write(JSON.stringify({ id: req.id, ok: false, error: String(e.message || e) }) + "\n");
  }
});
