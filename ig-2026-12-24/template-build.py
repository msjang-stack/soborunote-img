import os, subprocess

OUT = "/workspace/work/ig-claude56-editorial"
ANTHROPIC_IMG = "file:///workspace/work/soborunote-2026-12-23/images/20261223-anthropic-opus-sonnet-56.png"
OPENAI_IMG = "file:///workspace/work/soborunote-2026-12-23/images/20261223-openai-voyager.png"

COMMON_HEAD = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; margin: 0; padding: 0; }
  html, body {
    width: 1080px; height: 1350px; overflow: hidden;
    font-family: "Noto Sans CJK KR", "Noto Sans KR", sans-serif;
    -webkit-font-smoothing: antialiased;
  }
  .canvas {
    position: relative; width: 1080px; height: 1350px;
    padding: 72px 76px 68px;
    display: flex; flex-direction: column;
  }
  .topbar {
    display: flex; align-items: center; justify-content: space-between;
    font-size: 20px; font-weight: 700; letter-spacing: 0.14em;
    text-transform: uppercase;
  }
  .pill {
    display: inline-flex; align-items: center; gap: 10px;
    padding: 10px 20px; border-radius: 999px;
    font-size: 18px; font-weight: 700; letter-spacing: 0.08em;
  }
  .dot { width: 10px; height: 10px; border-radius: 50%; display: inline-block; }
  .footer {
    margin-top: auto;
    display: flex; align-items: center; justify-content: space-between;
    padding-top: 28px;
    font-size: 19px; font-weight: 500;
  }
  .browser {
    border-radius: 20px; overflow: hidden;
    box-shadow: 0 28px 70px -22px rgba(0,0,0,0.28);
  }
  .browser-bar {
    height: 44px; padding: 0 18px;
    display: flex; align-items: center; gap: 9px;
  }
  .bdot { width: 12px; height: 12px; border-radius: 50%; }
  .burl {
    margin-left: 14px; font-size: 15px; font-weight: 500;
    padding: 4px 16px; border-radius: 999px;
  }
</style>
</head>
<body>
"""

# ───────────────────────── SLIDE 1: COVER (Dark Split Editorial) ─────────────────────────
slide1 = COMMON_HEAD + f"""
<div class="canvas" style="
  background:
    radial-gradient(640px 560px at 14% 28%, rgba(217,107,67,0.38) 0%, rgba(217,107,67,0) 70%),
    radial-gradient(640px 560px at 90% 72%, rgba(56,189,248,0.28) 0%, rgba(56,189,248,0) 70%),
    linear-gradient(160deg, #0D1017 0%, #111520 55%, #0A0D13 100%);
  color: #F7F4EF;
">
  <div class="topbar" style="color:#9BA3B5;">
    <span class="pill" style="background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.14);color:#F7F4EF;">
      <span class="dot" style="background:#D96B43;"></span>AI BRIEF · 2026.12.21
    </span>
    <span style="color:#7C8599;">01 / 05</span>
  </div>

  <div style="margin-top: 138px;">
    <div style="font-size:26px;font-weight:700;color:#E59A7C;letter-spacing:0.06em;margin-bottom:26px;">
      같은 날 나온 두 프런티어 모델, 정반대 선택
    </div>
    <h1 style="font-size:96px;line-height:1.12;font-weight:900;letter-spacing:-0.04em;">
      클로드 5.6은<br>
      <span style="color:#F08C63;">무료까지 풀고,</span>
    </h1>
    <div style="height:26px;"></div>
    <h1 style="font-size:96px;line-height:1.12;font-weight:900;letter-spacing:-0.04em;">
      오픈AI는<br>
      <span style="color:#67CCF9;">초대제로 닫았다.</span>
    </h1>
    <div style="margin-top:52px;width:96px;height:6px;border-radius:3px;background:linear-gradient(90deg,#D96B43,#38BDF8);"></div>
    <p style="margin-top:42px;font-size:32px;line-height:1.58;color:#C5CCDA;font-weight:500;">
      앤트로픽 가격 동결 · 무료 기본 모델 전환<br>
      vs 오픈AI ‘GPT-Ada’ 보이저 파트너 전용
    </p>
  </div>

  <div style="margin-top:auto;display:flex;gap:20px;">
    <div style="flex:1;padding:28px 30px;border-radius:24px;background:rgba(217,107,67,0.12);border:1px solid rgba(217,107,67,0.42);">
      <div style="font-size:18px;font-weight:800;letter-spacing:0.12em;color:#F08C63;">ANTHROPIC</div>
      <div style="margin-top:8px;font-size:34px;font-weight:900;color:#FFFFFF;">OPEN</div>
      <div style="margin-top:6px;font-size:20px;color:#E7C8BC;">Opus · Sonnet 5.6</div>
    </div>
    <div style="flex:1;padding:28px 30px;border-radius:24px;background:rgba(56,189,248,0.10);border:1px solid rgba(56,189,248,0.38);">
      <div style="font-size:18px;font-weight:800;letter-spacing:0.12em;color:#67CCF9;">OPENAI</div>
      <div style="margin-top:8px;font-size:34px;font-weight:900;color:#FFFFFF;">INVITE ONLY</div>
      <div style="margin-top:6px;font-size:20px;color:#BBD8E8;">GPT-Ada · Voyager</div>
    </div>
  </div>

  <div class="footer" style="color:#6D7689;margin-top:34px;padding-top:22px;border-top:1px solid rgba(255,255,255,0.10);">
    <span>출처: Anthropic · OpenAI 공식 발표 (2026-12-21)</span>
    <span style="color:#F08C63;font-weight:700;">밀어서 보기 →</span>
  </div>
</div>
</body></html>
"""

# ───────────────────────── SLIDE 2: ANTHROPIC (Warm Editorial Paper) ─────────────────────────
slide2 = COMMON_HEAD + f"""
<div class="canvas" style="background:linear-gradient(180deg,#FAF7F2 0%,#F3EDE3 100%);color:#17181C;">
  <div class="topbar" style="color:#8B7E6D;">
    <span class="pill" style="background:#FFFFFF;border:1px solid #E5DCD0;color:#B8512B;">
      <span class="dot" style="background:#D96B43;"></span>01 · ANTHROPIC
    </span>
    <span>02 / 05</span>
  </div>

  <div style="margin-top:52px;">
    <h2 style="font-size:66px;line-height:1.18;font-weight:900;letter-spacing:-0.035em;">
      가격은 그대로,<br><span style="color:#C95A33;">무료 기본 모델</span>까지 바꿨다
    </h2>
    <p style="margin-top:20px;font-size:26px;color:#5E574E;font-weight:500;">
      2026년 12월 21일 공식 발표 원문 핵심 3가지
    </p>
  </div>

  <div class="browser" style="margin-top:44px;border:1px solid #DFD6C9;background:#FFFFFF;">
    <div class="browser-bar" style="background:#F2ECE3;border-bottom:1px solid #E4DBD0;">
      <span class="bdot" style="background:#E06C5B;"></span>
      <span class="bdot" style="background:#E4B554;"></span>
      <span class="bdot" style="background:#6CB47B;"></span>
      <span class="burl" style="background:#FFFFFF;color:#7D7366;border:1px solid #E5DDD2;">anthropic.com/claude-opus-5-6-and-sonnet-5-6</span>
    </div>
    <div style="width:100%;height:420px;overflow:hidden;background:#F7F3EC;">
      <img src="{ANTHROPIC_IMG}" style="width:100%;height:auto;display:block;" />
    </div>
  </div>
  <div style="margin-top:12px;font-size:16px;color:#8C8275;text-align:right;font-weight:500;">
    출처: Anthropic 공식 발표 화면 캡처 (2026-12-21)
  </div>

  <div style="margin-top:34px;display:flex;flex-direction:column;gap:16px;">
    <div style="display:flex;align-items:center;justify-content:space-between;padding:24px 28px;border-radius:20px;background:#FFFFFF;border:1px solid #E7DFD3;">
      <div>
        <div style="font-size:18px;font-weight:700;color:#C95A33;margin-bottom:4px;">API 가격 전 세대 동결</div>
        <div style="font-size:24px;font-weight:800;color:#17181C;">Opus 입력 $4 · 출력 $20 &nbsp;/&nbsp; Sonnet $2 · $10</div>
      </div>
      <div style="font-size:16px;font-weight:700;color:#8B7E6D;background:#F5EFE7;padding:8px 14px;border-radius:10px;white-space:nowrap;">100만 토큰당</div>
    </div>

    <div style="display:flex;gap:16px;">
      <div style="flex:1;padding:24px 26px;border-radius:20px;background:#1A1C22;color:#FFFFFF;">
        <div style="font-size:17px;font-weight:700;color:#F08C63;margin-bottom:6px;">무료 요금제</div>
        <div style="font-size:28px;font-weight:900;">Sonnet 5.6 기본</div>
        <div style="margin-top:6px;font-size:18px;color:#B8BFC9;">결제 없이 바로 사용</div>
      </div>
      <div style="flex:1;padding:24px 26px;border-radius:20px;background:#FFFFFF;border:1px solid #E7DFD3;">
        <div style="font-size:17px;font-weight:700;color:#C95A33;margin-bottom:6px;">연말 한도 최대 2배</div>
        <div style="font-size:28px;font-weight:900;color:#17181C;">12/21 ~ 1/3 (PT)</div>
        <div style="margin-top:6px;font-size:17px;color:#6E655A;">12/21 10시(PT) 이전 계정</div>
      </div>
    </div>
  </div>

  <div class="footer" style="color:#8B7E6D;border-top:1px solid #E2D9CC;">
    <span>고위험 영역(생물학·사이버·암호학·LLM 학습)은 이전 모델 우회</span>
    <span style="font-weight:700;color:#C95A33;">다음: 성능 →</span>
  </div>
</div>
</body></html>
"""

# ───────────────────────── SLIDE 3: BENCHMARKS (Obsidian Data Viz) ─────────────────────────
def bar_row(label, pct, max_pct, fill, text_color="#FFFFFF", tag=""):
    w = pct / max_pct * 100
    tag_html = f'<span style="margin-left:10px;font-size:14px;font-weight:700;color:{fill};padding:2px 9px;border-radius:999px;background:rgba(255,255,255,0.08);">{tag}</span>' if tag else ""
    return f"""
    <div style="margin-bottom:16px;">
      <div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:7px;">
        <div style="font-size:21px;font-weight:700;color:{text_color};">{label}{tag_html}</div>
        <div style="font-size:24px;font-weight:900;color:{text_color};font-variant-numeric:tabular-nums;">{pct:.1f}%</div>
      </div>
      <div style="width:100%;height:22px;border-radius:8px;background:rgba(255,255,255,0.08);overflow:hidden;">
        <div style="width:{w:.1f}%;height:100%;border-radius:8px;background:{fill};"></div>
      </div>
    </div>
    """

slide3 = COMMON_HEAD + f"""
<div class="canvas" style="
  background:
    radial-gradient(600px 500px at 86% 18%, rgba(217,107,67,0.22) 0%, transparent 70%),
    linear-gradient(170deg,#0E1117 0%,#141925 100%);
  color:#F7F4EF;
">
  <div class="topbar" style="color:#8B93A7;">
    <span class="pill" style="background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.14);color:#F08C63;">
      <span class="dot" style="background:#F08C63;"></span>02 · BENCHMARK
    </span>
    <span>03 / 05</span>
  </div>

  <div style="margin-top:44px;">
    <h2 style="font-size:58px;line-height:1.18;font-weight:900;letter-spacing:-0.035em;">
      성능은 <span style="color:#F08C63;">‘어느 시험’</span>이냐로<br>갈렸다
    </h2>
    <p style="margin-top:14px;font-size:22px;color:#A7B0C2;font-weight:500;">
      앤트로픽 공식 발표 수치 기준 · 독립 검증 전
    </p>
  </div>

  <div style="margin-top:36px;padding:26px 32px 10px;border-radius:24px;background:rgba(255,255,255,0.045);border:1px solid rgba(255,255,255,0.10);">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;">
      <div>
        <div style="font-size:15px;font-weight:800;letter-spacing:0.10em;color:#F08C63;">AGENTIC CODING</div>
        <div style="font-size:28px;font-weight:900;margin-top:2px;">FrontierCode 2.0</div>
      </div>
      <span style="font-size:15px;font-weight:700;color:#C8CFDC;background:rgba(255,255,255,0.08);padding:7px 14px;border-radius:999px;">코딩 1위 클로드</span>
    </div>
    {bar_row("Claude Opus 5.6", 57.6, 80, "#E07148", "#FFFFFF", "1위")}
    {bar_row("Claude Sonnet 5.6", 52.1, 80, "#D99473", "#E9ECF2")}
    {bar_row("Gemini 4 Neon", 46.2, 80, "#5B6A82", "#B8C0D0")}
    {bar_row("GPT-6.3 Astra", 44.1, 80, "#475368", "#A6B0C2")}
  </div>

  <div style="margin-top:20px;padding:26px 32px 10px;border-radius:24px;background:rgba(56,189,248,0.06);border:1px solid rgba(56,189,248,0.28);">
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:20px;">
      <div>
        <div style="font-size:15px;font-weight:800;letter-spacing:0.10em;color:#67CCF9;">WORK AUTOMATION</div>
        <div style="font-size:28px;font-weight:900;margin-top:2px;">AutomationBench 1.5</div>
      </div>
      <span style="font-size:15px;font-weight:700;color:#8FD9FC;background:rgba(56,189,248,0.16);padding:7px 14px;border-radius:999px;">순서 반대</span>
    </div>
    {bar_row("Gemini 4 Neon", 71.0, 80, "#38BDF8", "#FFFFFF", "+8.0%p")}
    {bar_row("Claude Opus 5.6", 63.0, 80, "#D96B43", "#E6E9F0")}
  </div>

  <div style="margin-top:22px;padding:20px 26px;border-radius:16px;background:rgba(255,255,255,0.05);border-left:5px solid #F08C63;font-size:19px;line-height:1.48;color:#CFD6E3;">
    최고 노력 설정 기준 · <strong style="color:#FFFFFF;">발표한 회사가 직접 돌린 결과</strong>이므로<br>실제 작업에서는 반드시 교차 확인이 필요합니다.
  </div>

  <div class="footer" style="color:#7C8599;border-top:1px solid rgba(255,255,255,0.10);">
    <span>출처: Anthropic 공식 발표 벤치마크 표 (2026-12-21)</span>
    <span style="color:#67CCF9;font-weight:700;">다음: 오픈AI →</span>
  </div>
</div>
</body></html>
"""

# ───────────────────────── SLIDE 4: OPENAI (Deep Navy-Slate) ─────────────────────────
slide4 = COMMON_HEAD + f"""
<div class="canvas" style="
  background:
    radial-gradient(620px 520px at 85% 22%, rgba(56,189,248,0.22) 0%, transparent 70%),
    linear-gradient(170deg,#08111E 0%,#0E1B2E 100%);
  color:#F2F6FB;
">
  <div class="topbar" style="color:#7E96B2;">
    <span class="pill" style="background:rgba(56,189,248,0.12);border:1px solid rgba(56,189,248,0.34);color:#7AD4FB;">
      <span class="dot" style="background:#38BDF8;"></span>03 · OPENAI
    </span>
    <span>04 / 05</span>
  </div>

  <div style="margin-top:56px;">
    <h2 style="font-size:66px;line-height:1.18;font-weight:900;letter-spacing:-0.035em;">
      GPT-Ada는<br><span style="color:#67CCF9;">초대받은 조직</span>만 쓴다
    </h2>
    <p style="margin-top:20px;font-size:26px;color:#A6BCD4;font-weight:500;">
      일반 구독자가 오늘 결제해 쓸 수 없는 구조
    </p>
  </div>

  <div class="browser" style="margin-top:46px;border:1px solid rgba(122,212,251,0.28);background:#0A0E14;">
    <div class="browser-bar" style="background:#131C2B;border-bottom:1px solid rgba(255,255,255,0.08);">
      <span class="bdot" style="background:#E06C5B;"></span>
      <span class="bdot" style="background:#E4B554;"></span>
      <span class="bdot" style="background:#6CB47B;"></span>
      <span class="burl" style="background:#0B1220;color:#8EA6C2;border:1px solid rgba(255,255,255,0.10);">openai.com/index/voyager/</span>
    </div>
    <img src="{OPENAI_IMG}" style="width:100%;height:auto;display:block;" />
  </div>
  <div style="margin-top:12px;font-size:16px;color:#7E96B2;text-align:right;font-weight:500;">
    출처: OpenAI 공식 발표 ‘Voyager’ 화면 캡처 (2026-12-21)
  </div>

  <div style="margin-top:42px;display:flex;flex-direction:column;gap:18px;">
    <div style="display:flex;align-items:center;gap:22px;padding:28px 30px;border-radius:22px;background:rgba(255,255,255,0.055);border:1px solid rgba(255,255,255,0.10);">
      <div style="width:52px;height:52px;border-radius:14px;background:rgba(56,189,248,0.16);color:#67CCF9;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:900;flex:none;">01</div>
      <div>
        <div style="font-size:27px;font-weight:800;color:#FFFFFF;">ChatGPT 구독에 미포함</div>
        <div style="margin-top:4px;font-size:20px;color:#A6BCD4;">소수 기업·연구기관 대상 ‘보이저’ 프로그램 전용</div>
      </div>
    </div>

    <div style="display:flex;align-items:center;gap:22px;padding:28px 30px;border-radius:22px;background:rgba(255,255,255,0.055);border:1px solid rgba(255,255,255,0.10);">
      <div style="width:52px;height:52px;border-radius:14px;background:rgba(56,189,248,0.16);color:#67CCF9;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:900;flex:none;">02</div>
      <div>
        <div style="font-size:27px;font-weight:800;color:#FFFFFF;">가격·일반 공개 일정 미공개</div>
        <div style="margin-top:4px;font-size:20px;color:#A6BCD4;">반도체 설계 · 로봇 제어 · 게임 제작 난제 우선 투입</div>
      </div>
    </div>

    <div style="display:flex;align-items:center;gap:22px;padding:28px 30px;border-radius:22px;background:rgba(56,189,248,0.10);border:1px solid rgba(56,189,248,0.28);">
      <div style="width:52px;height:52px;border-radius:14px;background:rgba(56,189,248,0.24);color:#FFFFFF;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:900;flex:none;">03</div>
      <div>
        <div style="font-size:27px;font-weight:800;color:#FFFFFF;">향후 일반 모델로 순차 반영 예정</div>
        <div style="margin-top:4px;font-size:20px;color:#BBD8E8;">Codex · API · 초기 파트너 플랫폼 경유 제공</div>
      </div>
    </div>
  </div>

  <div class="footer" style="color:#7E96B2;border-top:1px solid rgba(255,255,255,0.10);">
    <span>초기 파트너: AMD · Shopify · Epic Games · Diode Computers 등</span>
    <span style="color:#67CCF9;font-weight:700;">다음: 결론 →</span>
  </div>
</div>
</body></html>
"""

# ───────────────────────── SLIDE 5: SUMMARY + DISCUSSION ─────────────────────────
slide5 = COMMON_HEAD + f"""
<div class="canvas" style="background:linear-gradient(180deg,#FAF7F2 0%,#F1EAE0 100%);color:#17181C;">
  <div class="topbar" style="color:#8B7E6D;">
    <span class="pill" style="background:#FFFFFF;border:1px solid #E5DCD0;color:#17181C;">
      <span class="dot" style="background:#17181C;"></span>04 · TAKEAWAY
    </span>
    <span>05 / 05</span>
  </div>

  <div style="margin-top:86px;text-align:center;">
    <div style="font-size:24px;font-weight:800;letter-spacing:0.12em;color:#C95A33;">CONCLUSION</div>
    <h2 style="margin-top:18px;font-size:74px;line-height:1.18;font-weight:900;letter-spacing:-0.04em;">
      오늘 바로 쓸 수 있는<br>새 모델은 클로드 쪽
    </h2>
  </div>

  <div style="margin-top:62px;display:flex;gap:22px;">
    <div style="flex:1;padding:38px 32px;border-radius:28px;background:#1A1C22;color:#FFFFFF;box-shadow:0 24px 55px -25px rgba(26,28,34,0.45);">
      <div style="display:inline-block;padding:8px 16px;border-radius:999px;background:rgba(240,140,99,0.20);color:#F08C63;font-size:18px;font-weight:800;letter-spacing:0.06em;">여는 쪽</div>
      <div style="margin-top:20px;font-size:40px;font-weight:900;">클로드 5.6</div>
      <div style="margin-top:26px;font-size:23px;line-height:1.68;color:#D8DCE4;">
        ✓ API 가격 동결<br>
        ✓ 무료 기본 모델 전환<br>
        ✓ 연말 한도 최대 2배
      </div>
    </div>

    <div style="flex:1;padding:38px 32px;border-radius:28px;background:#FFFFFF;border:2px solid #D9D0C3;color:#17181C;">
      <div style="display:inline-block;padding:8px 16px;border-radius:999px;background:#E6F4FC;color:#0284C7;font-size:18px;font-weight:800;letter-spacing:0.06em;">닫는 쪽</div>
      <div style="margin-top:20px;font-size:40px;font-weight:900;">GPT-Ada</div>
      <div style="margin-top:26px;font-size:23px;line-height:1.68;color:#47505C;">
        · 초대받은 조직 전용<br>
        · ChatGPT 미포함<br>
        · 가격·공개일 미공개
      </div>
    </div>
  </div>

  <div style="margin-top:58px;padding:42px 40px;border-radius:28px;background:linear-gradient(135deg,#C95A33 0%,#B44722 100%);color:#FFFFFF;text-align:center;box-shadow:0 24px 60px -24px rgba(180,71,34,0.5);">
    <div style="font-size:20px;font-weight:700;letter-spacing:0.10em;color:rgba(255,255,255,0.82);">QUESTION</div>
    <div style="margin-top:14px;font-size:40px;line-height:1.32;font-weight:900;letter-spacing:-0.02em;">
      여러분은 어느 쪽이 맞다고 보세요?<br>
      <span style="font-size:28px;font-weight:600;color:#FDE6DD;">댓글로 지금 쓰는 메인 AI를 남겨 주세요</span>
    </div>
  </div>

  <div class="footer" style="color:#8B7E6D;border-top:1px solid #DFD5C7;">
    <span>출처: Anthropic · OpenAI 공식 발표 (2026-12-21)</span>
    <span style="font-weight:700;color:#17181C;">저장해 두고 비교하기</span>
  </div>
</div>
</body></html>
"""

slides = [("slide1", slide1), ("slide2", slide2), ("slide3", slide3), ("slide4", slide4), ("slide5", slide5)]
chrome = "/workspace/pw-browsers/chromium_headless_shell-1254/chrome-headless-shell-linux64/chrome-headless-shell"
env = os.environ.copy()
env["LD_LIBRARY_PATH"] = "/workspace/.tools/chromedeps/root/usr/lib/x86_64-linux-gnu:/workspace/tmp/chromelibs/root/usr/lib/x86_64-linux-gnu:/workspace/.tools/lo/root/usr/lib/x86_64-linux-gnu:" + env.get("LD_LIBRARY_PATH", "")

for name, html in slides:
    hp = f"{OUT}/{name}.html"
    pp = f"{OUT}/{name}.png"
    with open(hp, "w", encoding="utf-8") as f:
        f.write(html)
    cmd = [
        chrome, "--no-sandbox", "--disable-gpu",
        "--disable-dev-shm-usage", "--hide-scrollbars",
        f"--window-size=1080,1350",
        "--force-device-scale-factor=1",
        f"--screenshot={pp}",
        f"file://{hp}"
    ]
    r = subprocess.run(cmd, env=env, capture_output=True, text=True)
    print(name, r.returncode, os.path.exists(pp), os.path.getsize(pp) if os.path.exists(pp) else 0)
