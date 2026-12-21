# Otterly Health Lite 🦦 수달 몸 일기

[English](README.md) | [中文](README.zh-CN.md) | [日本語](README.ja.md) | **한국어**

**오늘 당신이 피곤한지 아는 수달.**

Otterly Health는 몸의 숫자를 한눈에 보이는 한 페이지로 바꿉니다. HRV에 따라 표정이 바뀌는 수달, 알아서 계산되는 수면 점수, 기분 달력, 생리 카운트다운, 그리고 눈 뜨자마자 보이는 홈 화면 위젯까지.

**[▶ 설치 없이 데모 체험하기](https://magnolooo.github.io/otterly-health-lite/)** — 계정 없이 브라우저에서 바로 돌아가고, 데모 데이터라고 명확히 표시합니다.
**스킬 설치** (Claude Code, Codex 등 에이전트 클라이언트용):

```sh
npx skills add magnolooo/otterly-health-lite
```

![Otterly Health Lite 한국어 데모: 연노란 페이지에 수달 HRV 상태, 수면 점수, 기분 달력, 생리 카운트다운](docs/screenshot-ko.png)

데모는 **English / 中文 / 日本語 / 한국어** 전환이 됩니다(기본값은 영어). 설명 문구와 미리보기 스크린샷도 고른 언어를 따라 바뀝니다. 스크린샷: [English](docs/screenshot-en.png) · [中文](docs/screenshot-zh.png) · [日本語](docs/screenshot-ja.png) · [한국어](docs/screenshot-ko.png)

데모는 **완전판과 같은 화면**을 씁니다 — 연노란 배경, 따뜻한 픽셀 수달, 큰 글씨, 캡슐 버튼. 완전판에서 사는 건 기능(Apple 건강 동기화, 손목 온도 배란 예측, 장기 추세 해석, 테마, 기분 월간 리포트)이지 화면이 아닙니다.

## 무료판에 있는 것

- **HRV 몸 상태 네 단계** — 완전 릴랙스 / Chill / Tense / 스트레스. 당신 자신의 HRV 분포를 기준으로 판단하고 에너지 바로 보여줍니다.
- **수면 점수** — 수면 시간 50 + 규칙성 30 + 중단 20, 자동으로 계산합니다(`skills/otterly-health-lite/scripts/sleep_score.py`).
- **기분 달력** — 저녁에 오늘 기분을 고르면 달력이 수달 얼굴로 채워집니다.
- **생리 카운트다운** — 주기 평균으로 한 기본 예측이며, 추정값이라고 표시합니다.
- **7일 추세** — 지난 일주일 수면 점수를 간단한 막대로.
- **위젯 미리보기** — iPhone 홈 화면 위젯 레이아웃.

## 무료 vs 완전판

| | Lite(이 저장소) | Otterly Health 완전판 |
|---|---|---|
| 수달 HRV 상태 / 수면 점수 / 기분 달력 / 생리 예측 / 위젯 | ✅ 데모 + 스킬 | ✅ Apple 건강에서 동기화 |
| 추세 | 최근 7일 | 장기 추세 해석 |
| 손목 온도 패턴 / 배란 예측 | — | ✅ |
| 테마 꾸미기 / 기분 월간 리포트 / 잠꼬대 메모 | — | ✅ |
| 가격 | 무료 | Capafy US$4.99 일회성 구매 |

**완전판:** https://capafy.ai/zh/agent/otterly-health-%E5%B0%8F%E6%B0%B4%E7%8D%AD%E6%97%A5%E8%AE%B0-apple%E5%81%A5%E5%BA%B7-hrv-%E7%9D%A1%E7%9C%A0%E5%88%86-%E5%A7%A8%E5%A6%88%E9%A2%84%E6%B5%8B-%E5%B0%8F%E7%BB%84%E4%BB%B6/6201281932
(US$4.99 일회성 구매, 구독 없음.)

## 솔직한 사용 조건과 한계

- 데모는 아무것도 필요 없습니다. 스킬은 스킬을 실행할 수 있는 에이전트 클라이언트가 필요합니다. **완전판**은 Apple 건강이 있는 iPhone이 필요하고, 손목 온도는 지원하는 Apple Watch가 필요합니다.
- 처음 열 때는 자동 동기화하지 않습니다. 한 번 수동으로 동기화하면 이후 열 때마다 동기화하고, 아침에는 지난밤 수면에 맞춥니다. 가져오지 못한 데이터는 없는 그대로 보여주며 지어내지 않습니다.
- 데모 데이터는 시뮬레이션이며 "데모"라고 표시하고, 한 번 눌러 지울 수 있습니다.
- **개인정보:** 건강 데이터는 당신 자신의 공간/로컬에만 저장됩니다. 제3자 업로드도, 추적도 없습니다.
- 일기와 자기 관찰 도구이며 **의료기기가 아닙니다**. 진단이나 치료 조언을 하지 않습니다. 생리/배란 수치는 추정값입니다.

## 자매 프로젝트

- [Otterly Lucky Lite](https://github.com/magnolooo/otterly-lucky-lite) — 매일 운세, 수달 라디오, 르노르망.
- [Otterly Daily Lite](https://github.com/magnolooo/otterly-daily-lite) — 당신의 AI에게도 일정표를.

## 라이선스

코드와 글은 MIT([LICENSE](LICENSE) 참고). 수달 캐릭터, 소재, UI 디자인은 저작자의 것이며 **MIT 적용 대상이 아닙니다**. [ASSETS.md](ASSETS.md)를 보세요.
