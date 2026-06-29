# Like Rich 설치 가이드

이 문서는 Claude Code와 Codex 사용자를 위한 `like-rich` 설치 가이드입니다. 영어 기본 문서는 [INSTALL.md](INSTALL.md)입니다.

## 빠른 시작

1. 사용하는 에이전트의 로컬 skills 폴더에 `like-rich`를 설치합니다.
2. Claude Code 또는 Codex를 재시작합니다.
3. 프롬프트에서 `$like-rich`를 호출합니다.

## 요구사항

- Git.
- Claude Code 또는 Codex.
- `https://github.com/suhanlee/like-rich` 저장소를 clone할 수 있는 네트워크 접근.

## Claude Code에 설치

Claude Code를 열고 아래 문장을 그대로 붙여 넣으세요. Claude가 나머지를 처리합니다.

> Install like-rich: run **`git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.claude/skills/like-rich`** then restart Claude Code. After restart, use `$like-rich` to screen stocks, calculate fair value, compare investor mental models, and write sourced investment research reports.

직접 실행할 명령:

```bash
git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.claude/skills/like-rich
```

확인:

```bash
cat ~/.claude/skills/like-rich/VERSION
test -f ~/.claude/skills/like-rich/SKILL.md
```

## Codex에 설치

Codex를 열고 아래 문장을 그대로 붙여 넣으세요. Codex가 나머지를 처리합니다.

> Install like-rich: run **`git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.codex/skills/like-rich`** then restart Codex. After restart, use `$like-rich` to screen stocks, calculate fair value, compare investor mental models, and write sourced investment research reports.

직접 실행할 명령:

```bash
git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.codex/skills/like-rich
```

확인:

```bash
cat ~/.codex/skills/like-rich/VERSION
test -f ~/.codex/skills/like-rich/SKILL.md
```

## Claude Code와 Codex에 모두 설치

```bash
git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.claude/skills/like-rich
git clone --single-branch --depth 1 https://github.com/suhanlee/like-rich.git ~/.codex/skills/like-rich
```

설치 후 두 앱을 모두 재시작하세요.

## 업데이트

Claude Code:

```bash
cd ~/.claude/skills/like-rich && git pull
```

Codex:

```bash
cd ~/.codex/skills/like-rich && git pull
```

업데이트 후 앱을 재시작해야 skill metadata가 다시 로드됩니다.

## 로컬 개발용 설치

스킬을 로컬에서 편집하면서 바로 반영하고 싶다면 clone 대신 symlink를 사용하세요.

Claude Code:

```bash
ln -s /path/to/like-rich-skill ~/.claude/skills/like-rich
```

Codex:

```bash
ln -s /path/to/like-rich-skill ~/.codex/skills/like-rich
```

이미 설치된 경로가 있다면 먼저 백업 경로로 옮깁니다.

```bash
mv ~/.claude/skills/like-rich ~/.claude/skills/like-rich.backup
mv ~/.codex/skills/like-rich ~/.codex/skills/like-rich.backup
```

직접 설치한 `like-rich` 경로인지 확인한 뒤 옮기세요.

## 첫 프롬프트 예시

```text
$like-rich 한국 시장에서 저평가되어 있고 장기적으로 우상향할 수 있는 종목 20개를 골라줘.
```

```text
$like-rich 삼성전자를 버핏, 그레이엄, 소로스, 사이먼스 관점으로 분석해줘.
```

## 문제 해결

**스킬이 보이지 않나요?** 설치 후 Claude Code 또는 Codex를 재시작하세요.

**업데이트가 반영되지 않나요?** skills 폴더에 clone했다면 해당 폴더에서 `git pull`을 실행하세요. symlink를 사용했다면 원본 프로젝트를 업데이트하세요.

**invalid skill 오류가 나나요?** `SKILL.md`가 있는지 확인하고, 파일 맨 위 YAML frontmatter에 `name: like-rich`가 있는지 확인하세요.
