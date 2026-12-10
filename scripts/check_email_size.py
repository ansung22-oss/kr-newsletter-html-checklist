#!/usr/bin/env python3
"""발송 전 이메일 HTML 점검: 용량(Gmail 102KB) · 외부 이미지 · alt 누락.

사용법:
    python3 check_email_size.py mail.html [mail2.html ...] [--limit 102]

    --limit  Gmail 클리핑 기준(KB). 기본 102. 여유를 두려면 80을 권장합니다.

종료 코드: 문제가 있으면 1, 없으면 0 (CI 에서 그대로 쓸 수 있습니다)
"""
import re
import sys
from pathlib import Path

LIMIT, WARN = 102.0, 80.0
IMG = re.compile(r"<img\b[^>]*>", re.I | re.S)
SRC = re.compile(r"""\bsrc\s*=\s*["']?([^"'\s>]+)""", re.I)
ALT = re.compile(r"""\balt\s*=\s*(["'])(.*?)\1""", re.I | re.S)
CSS_URL = re.compile(r"""url\(\s*["']?(https?://[^)"']+)""", re.I)


def check(path: Path, limit: float) -> bool:
    raw = path.read_bytes()
    html = raw.decode("utf-8", "replace")
    kb = len(raw) / 1024
    external, insecure, no_alt, inline = [], [], [], 0

    for tag in IMG.findall(html):
        m = SRC.search(tag)
        src = m.group(1) if m else ""
        if src.startswith("https://"):
            external.append(src)
        elif src.startswith("http://"):
            external.append(src)
            insecure.append(src)
        elif src.startswith("data:"):
            inline += 1
        if not ALT.search(tag):
            no_alt.append(src or "(src 없음)")
    external += [u for u in CSS_URL.findall(html) if u not in external]

    ok = kb <= limit and not insecure and not no_alt
    print(f"\n■ {path}  ({len(raw):,} bytes, {kb:.1f}KB)")
    state = "초과 — Gmail 에서 잘립니다" if kb > limit else ("주의 — 여유가 적습니다" if kb > WARN else "정상")
    print(f"  · 용량      {kb:.1f}KB / 기준 {limit:.0f}KB  →  {state}")
    print(f"  · 외부 이미지 {len(external)}개" + (f", http {len(insecure)}개(https 로 바꾸세요)" if insecure else ""))
    print(f"  · base64 이미지 {inline}개" + ("  → 용량에 그대로 포함됩니다" if inline else ""))
    print(f"  · alt 누락   {len(no_alt)}개" + (f"  →  {', '.join(no_alt[:3])}" if no_alt else ""))
    for u in external[:5]:
        print(f"      {u}")
    if len(external) > 5:
        print(f"      ... 외 {len(external) - 5}개")
    return ok


def main() -> int:
    args = sys.argv[1:]
    limit = LIMIT
    if "--limit" in args:
        i = args.index("--limit")
        limit = float(args[i + 1])
        del args[i:i + 2]
    if not args:
        print(__doc__.strip())
        return 2
    files = [Path(a) for a in args]
    missing = [f for f in files if not f.is_file()]
    for f in missing:
        print(f"파일 없음: {f}")
    results = [check(f, limit) for f in files if f.is_file()]
    if not results:
        return 2
    print("\n" + ("통과: 발송 전 점검에 걸린 항목이 없습니다." if all(results) else "확인 필요: 위 항목을 고친 뒤 다시 실행하세요."))
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
