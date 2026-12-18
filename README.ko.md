# Blender Procedural

[AI에게 작업 맡기기](#ai에게-작업-맡기기) · [스킬과 플러그인](https://github.com/TheIrumStudio/creative-plugins) · [작품과 요청 예시](https://theirumstudio.github.io/creative-plugins/) · [MCP Registry](https://registry.modelcontextprotocol.io/?q=irum-creative-mcp)

[**Ocean Forge에서 조사선 보기**](https://github.com/TheIrumStudio/ocean-forge) · [ZIP](https://github.com/TheIrumStudio/blender-procedural/archive/refs/heads/main.zip)

선체 단면부터 난간, 윈치, 크레인까지 파이썬으로 조립해 조사선을 만듭니다. 작은 JSON 파일로 직접 구조물을 설계할 수도 있습니다. 실행하면 편집 가능한 Blender 장면과 정적 GLB, 모델 검증 보고서가 생깁니다.

[English](README.md) · [도형 작성법](skills/blender-procedural/references/design.md) · [Codex 스킬](skills/blender-procedural/SKILL.md) · [이용 조건](LICENSE)

![Blender Workbench · Haemu 07](docs/model.jpg)

<details>
<summary>바다에 띄운 모습</summary>

![바다 장면에서 본 조사선 해무 07](docs/preview.jpg)

</details>

**해무 07**은 Blender 5.2.2 기준 메시 그룹 8개와 삼각형 48,992개로 구성됩니다. 생성 범위는 조사선입니다. 사진의 바다, 조명과 움직임은 별도 WebGL 장면에서 구현했습니다.

## 두 예제 실행하기

glTF 내보내기 기능이 있는 Blender 5.2를 설치하고 터미널에서 `blender` 명령을 사용할 수 있게 준비합니다. 저장소 최상위에서 원하는 명령을 실행하세요. 첫 줄은 조사선, 둘째 줄은 항구 등표를 만듭니다. Blender 내장 파이썬을 사용하며 API 키나 외부 모델이 필요 없습니다.

```sh
blender -b --factory-startup --python-exit-code 1 -P skills/blender-procedural/scripts/generate.py -- --haemu --out out/haemu
blender -b --factory-startup --python-exit-code 1 -P skills/blender-procedural/scripts/generate.py -- --design skills/blender-procedural/assets/beacon.json --ao 0.4 --out out/beacon
```

출력 폴더의 `model.blend`를 열고 Home 키로 전체를 봅니다. 조사선에서는 크레인을 숨겨 갑판 구조를 살펴보세요. `model.glb`는 위쪽이 Y축이며 주변 구조물에 가려지는 빛의 양을 꼭짓점 색으로 근사합니다. `report.json`에는 위쪽이 Z축인 Blender 좌표계로 모델 범위를 미터 단위로 기록합니다. 매번 새 출력 폴더를 지정하세요. 기존 폴더와 Blender 편집 화면에서는 실행을 거부합니다.

## 직접 설계하기

[beacon.json](skills/blender-procedural/assets/beacon.json)을 복사해 등색을 바꾸거나 탑의 단면을 조정하고, 새 파일을 `--design`에 지정하세요. [도형 작성법](skills/blender-procedural/references/design.md)에 기본 도형 5종과 반복 배치 방법이 있습니다. 더 정교한 형태는 [파이썬 도구](skills/blender-procedural/scripts/meshkit.py)와 [조사선 설계 코드](skills/blender-procedural/scripts/haemu.py)를 참고하세요.

자연어로 설계하려면 `skills/blender-procedural` 폴더 전체를 작업 프로젝트의 `.agents/skills/` 아래에 복사합니다. Codex가 요청을 설계 파일이나 코드로 변환하고, 생성기가 JSON 설계 파일 또는 조사선 제작 코드를 실행합니다.

> $blender-procedural 높이 6m의 항구 등표를 만들어줘. 위로 갈수록 좁아지는 상아색 탑에 황동 기둥 4개와 주황색 지붕을 달아줘. 설계 JSON, Blender 장면, GLB를 저장하고 높이와 삼각형 수를 확인해줘.

## 검증과 한계

`python3 tests/smoke.py --full`로 두 모델의 제작과 잘못된 입력 거부, 덮어쓰기 방지를 확인할 수 있습니다. 내보낼 때 메시 수, 삼각형 수, 법선과 색상 속성을 검사합니다. 정적 시각화용 모델이라 부품이 서로 겹치거나 관 끝이 열려 있을 수 있습니다. 제작이나 충돌 판정에 쓰기 전에는 형상을 따로 확인하세요.

## AI에게 작업 맡기기

사용하는 AI에 맞춰 **한 가지** 방식으로 설치하세요. 터미널에서 명령을 실행하고 AI를 다시 연 뒤 아래 요청을 붙여 넣으세요. 예제 스크립트 자체에는 유료 모델 API가 필요 없습니다.

**실행 환경**  glTF 내보내기를 지원하는 Blender 5.2를 PATH에 등록하세요. 정적 모델용입니다.

### 플러그인 또는 스킬 설치

**Claude Code**

```sh
claude plugin marketplace add TheIrumStudio/creative-plugins
claude plugin install blender-procedural@theirumstudio
```

**Codex CLI**

```sh
codex plugin marketplace add TheIrumStudio/creative-plugins
codex plugin add blender-procedural@theirumstudio
```

[스튜디오 마켓플레이스](https://github.com/TheIrumStudio/creative-plugins)는 클라이언트마다 처음 한 번만 추가하세요. 아래 명령은 사용하는 도구에 맞는 부분만 실행하세요.

```sh
# Google Antigravity
agy plugin install https://github.com/TheIrumStudio/blender-procedural

# Gemini CLI
gemini extensions install https://github.com/TheIrumStudio/blender-procedural --ref=v1.1.0

# GitHub Copilot CLI
copilot plugin marketplace add TheIrumStudio/creative-plugins
copilot plugin install blender-procedural@theirumstudio

# Cursor / Agent Skills
npx skills add TheIrumStudio/blender-procedural --skill blender-procedural -a cursor
```

다른 AI나 스킬을 선택하려면 다음 명령으로 설치 목록을 여세요. `npx skills add TheIrumStudio/blender-procedural` 또는 [skills/](skills/)에서 필요한 폴더 전체를 라이선스와 에셋까지 프로젝트의 `.agents/skills/` 또는 `.claude/skills/`에 복사하세요.

### 복사해서 쓸 요청문

Claude Code에서는 플러그인 명령을, Codex에서는 달러 기호가 붙은 스킬 이름을 아래 요청문 앞에 붙이세요. Gemini, Antigravity, Copilot, Cursor에서는 스킬 이름과 요청을 함께 적으세요.

**[blender-procedural](skills/blender-procedural/SKILL.md)** · Claude Code `/blender-procedural:blender-procedural` · Codex `$blender-procedural`

> 기본 해무 조사선을 새 폴더에 생성해 줘. model.blend, model.glb, report.json을 전달하고 메시 그룹 8개와 삼각형 48,992개인지 확인해 줘.

**직접 변경하기**

> beacon.json의 복사본으로 높이 6m의 상아색 등표와 구리 지붕을 만들어 줘. 원본은 유지하고 실제 높이를 검증해 줘.

로컬 실행 기능이 없는 채팅에서는 해당 SKILL.md를 첨부하거나 링크를 주고 “수정할 파일, 실행 명령, 검증 방법을 적고 미실행 단계는 구분해 줘”라고 요청하세요. 링크만으로 내 컴퓨터의 도구가 실행되지는 않습니다.

[다섯 스킬과 선택형 읽기 전용 MCP 안내](https://github.com/TheIrumStudio/creative-plugins) · [비영리 무료](LICENSE) · [영리 이용 전 유료 서면 계약](COMMERCIAL.md)

## 이용 조건

© 2026 The Irum Studio Co., Ltd. [비영리 이용은 무료](LICENSE)입니다. [영리 이용](COMMERCIAL.md)은 사전에 별도 유료 서면 계약을 체결해야 합니다. Blender는 자체 이용 조건이 적용되는 별도 프로그램입니다.

상업 이용 문의와 이용 등록(선택): [theirumstudio.com/license](https://theirumstudio.com/license/)
