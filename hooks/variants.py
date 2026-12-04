"""환경별 변형 빌드(공통 / ktec) — mkdocs.yml 의 hooks 로 두 빌드 모두에서 돈다.

변형 이름은 설정의 `extra.variant` 다(공통 빌드 = common, KTEC 빌드 = ktec, mkdocs-ktec.yml).
변형마다 다른 부분은 아래 네 가지로만 표현한다. 문서 작업자는 1·3 만 알면 된다.

1. 구간 표시(HTML 주석) — 변형 이름을 앞에 붙인다.
       <!-- ktec:hide -->  …  <!-- /ktec:hide -->   KTEC 판에서만 뺀다
       <!-- ktec:only -->  …  <!-- /ktec:only -->   KTEC 판에만 넣는다
   표 한가운데에 써도 된다(표시 줄은 빌드 때 지워진다). 들여쓰기 안(콜아웃·탭)에서도 같다.

2. 주소 바꾸기 — `extra.replace` 의 {찾을 글자: 바꿀 글자} 를 본문 전체에 적용한다.

3. 캡처 바꾸기 — 이미지 `foo.png` 옆에 `foo.ktec.png` 가 있으면 KTEC 판은 그 파일을 쓴다.

4. 모델 표 거르기 — `extra.models_allowed` 가 있으면, `extra.models_pages` 에 적은 페이지의
   첫 칸 제목이 「모델」「모델명」인 표에서
   목록에 없는 모델 줄을 뺀다. 줄이 다 빠진 표가 든 탭(=== "…")·소제목(###) 구간도 통째로 뺀다.
   이름 비교는 대소문자·띄어쓰기·기호·괄호 안 글자를 무시한다(「GPT 6.1 Sol」=「GPT-6.1 Sol」).
"""

from __future__ import annotations

import logging
import os
import re

log = logging.getLogger("mkdocs.hooks.variants")

_BLOCK = re.compile(
    r"^[ \t]*<!--\s*(?P<v>[\w-]+):(?P<mode>only|hide)\s*-->[ \t]*\n"
    r"(?P<body>.*?)"
    r"^[ \t]*<!--\s*/(?P=v):(?P=mode)\s*-->[ \t]*(?:\n|\Z)",
    re.S | re.M,
)
_IMAGE = re.compile(r"(!\[[^\]]*\]\()([^)\s]+)")
_ROW = re.compile(r"^\s*\|(.*)\|\s*$")
_SEP = re.compile(r"^\s*\|\s*:?-{3,}")
_MODEL_HEADERS = {"모델", "모델명"}


def _norm(name: str) -> str:
    name = re.sub(r"\(.*?\)", "", name)
    return re.sub(r"[^0-9a-z가-힣]", "", name.lower())


def _first_cell(line: str) -> str:
    m = _ROW.match(line)
    if not m:
        return ""
    return m.group(1).split("|")[0].replace("**", "").replace("`", "").strip()


def _apply_blocks(md: str, variant: str) -> str:
    def repl(m: re.Match) -> str:
        hit = m.group("v") == variant
        keep = hit if m.group("mode") == "only" else not hit
        return m.group("body") if keep else ""

    prev = None
    while prev != md:  # 겹친 구간도 안쪽부터 풀리게
        prev = md
        md = _BLOCK.sub(repl, md)
    return md


def _swap_images(md: str, page_src: str, docs_dir: str, variant: str) -> str:
    page_dir = os.path.dirname(os.path.join(docs_dir, page_src))

    def repl(m: re.Match) -> str:
        path = m.group(2)
        if "://" in path:
            return m.group(0)
        stem, ext = os.path.splitext(path)
        alt = f"{stem}.{variant}{ext}"
        if os.path.exists(os.path.normpath(os.path.join(page_dir, alt))):
            return m.group(1) + alt
        return m.group(0)

    return _IMAGE.sub(repl, md)


def _filter_models(lines: list[str], allowed: set[str], removed: list[str]) -> tuple[list[str], set[int]]:
    """모델 표의 허용 안 된 줄을 뺀다. 돌려주는 집합 = 모델 줄이 하나도 안 남은 표의 머리줄 위치(새 lines 기준)."""
    out: list[str] = []
    emptied: set[int] = set()
    i = 0
    while i < len(lines):
        line = lines[i]
        is_model_table = (
            i + 1 < len(lines)
            and _ROW.match(line)
            and _SEP.match(lines[i + 1])
            and _first_cell(line) in _MODEL_HEADERS
        )
        if not is_model_table:
            out.append(line)
            i += 1
            continue
        head_at = len(out)
        out += [line, lines[i + 1]]
        kept = 0
        i += 2
        while i < len(lines) and _ROW.match(lines[i]):
            name = _first_cell(lines[i])
            if _norm(name) in allowed:
                out.append(lines[i])
                kept += 1
            else:
                removed.append(name)
            i += 1
        if kept == 0:
            emptied.add(head_at)
    return out, emptied


def _indent(line: str) -> int:
    return len(line) - len(line.lstrip(" "))


def _drop_empty_regions(lines: list[str], emptied: set[int]) -> list[str]:
    """빈 모델 표를 품은 탭·### 구간을 뺀다. 구간에 살아 있는 모델 표가 있으면 그대로 둔다."""
    if not emptied:
        return lines
    model_heads = {
        i for i in range(len(lines) - 1)
        if _ROW.match(lines[i]) and _SEP.match(lines[i + 1]) and _first_cell(lines[i]) in _MODEL_HEADERS
    }
    live = model_heads - emptied
    drop: set[int] = set()

    def region_end(start: int, is_end) -> int:
        j = start + 1
        while j < len(lines) and not is_end(lines[j]):
            j += 1
        while j - 1 > start and (not lines[j - 1].strip() or lines[j - 1].strip() == "---"):
            j -= 1  # 구간 끝의 빈 줄·구분선은 남긴다
        return j

    for i, line in enumerate(lines):
        tab = re.match(r"^( *)=== ", line)
        if tab:
            ind = len(tab.group(1))
            end = region_end(i, lambda l: l.strip() != "" and _indent(l) <= ind)
        elif line.startswith("### "):
            end = region_end(i, lambda l: bool(re.match(r"^#{1,3} ", l)))
        else:
            continue
        span = range(i, end)
        if any(h in span for h in emptied) and not any(h in span for h in live):
            drop.update(span)
    return [l for k, l in enumerate(lines) if k not in drop]


def on_page_markdown(markdown: str, page, config, files):
    extra = config.get("extra") or {}
    variant = extra.get("variant", "common")

    markdown = _apply_blocks(markdown, variant)
    if variant != "common":
        markdown = _swap_images(markdown, page.file.src_path, config["docs_dir"], variant)
    for old, new in (extra.get("replace") or {}).items():
        markdown = markdown.replace(old, new)

    allowed_names = extra.get("models_allowed")
    if allowed_names and page.file.src_path in (extra.get("models_pages") or []):
        allowed = {_norm(n) for n in allowed_names}
        removed: list[str] = []
        lines, emptied = _filter_models(markdown.split("\n"), allowed, removed)
        lines = _drop_empty_regions(lines, emptied)
        markdown = "\n".join(lines)
        if removed:
            log.info("[%s] %s: 모델 %d줄 뺌 — %s", variant, page.file.src_path, len(removed), ", ".join(dict.fromkeys(removed)))
    return markdown
