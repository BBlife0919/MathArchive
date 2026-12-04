#!/usr/bin/env node
/**
 * stdin 으로 JSONL { "id": <any>, "latex": "...", "display": bool } 을 한 줄씩 받아,
 * 프론트(rehype-katex, 옵션 커스텀 없음 — frontend/src/components/content/QuestionContent.tsx)와
 * 똑같은 기본 옵션(katex.renderToString(latex, {displayMode, throwOnError: true}))으로
 * 실제 렌더를 시도하고, 성공/실패를 stdout 에 JSONL { "id", "ok", "error"? } 로 돌려준다.
 *
 * katex 모듈은 frontend/node_modules 에서 해석한다 (frontend/package.json 의
 * katex@^0.18.1 그대로 — 실제 서비스가 쓰는 버전과 동일해야 검사 결과가 의미있다).
 */
"use strict";

const path = require("path");
const readline = require("readline");

const katex = require(path.join(__dirname, "..", "frontend", "node_modules", "katex"));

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
