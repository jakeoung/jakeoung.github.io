# Computational Imaging & Perception Lab

내용은 **Markdown으로 편집**하고, GitHub Actions가 HTML을 만들어 GitHub Pages에 배포합니다.

## GitHub에서 내용 수정하기

1. 아래 표에서 수정할 파일을 엽니다.
2. 연필 아이콘 **Edit this file**을 누릅니다.
3. Markdown 내용을 수정하고 **Commit changes**로 `main`에 저장합니다.
4. **Actions → Deploy website to GitHub Pages**가 성공하면 홈페이지에도 반영됩니다.

| 페이지 | 편집할 파일 | 게시 주소 |
| --- | --- | --- |
| Home | [content/home.md](content/home.md) | `index.html` |
| Director | [content/director.md](content/director.md) | `director.html` |
| Members | [content/members.md](content/members.md) | `members.html` |
| Publication | [content/publications.md](content/publications.md) | `publication.html` |
| Research | [content/research.md](content/research.md) | `research.html` |
| Teaching&Learning | [content/lectures.md](content/lectures.md) | `lecturenotes.html` |

생성된 `_site/`의 HTML은 직접 수정하지 않습니다. 다음 배포 때 Markdown으로부터 다시 생성됩니다.

## Markdown 편집 예시

```markdown
# 페이지 제목

## 소제목

일반 문단입니다. **굵게** 또는 *기울임*을 쓸 수 있습니다.

- 첫 번째 항목
- 두 번째 항목
    - 하위 항목은 공백 네 칸을 들여씁니다.

[링크 이름](https://example.com)

---

## 다음 구역

![사진 설명](../assets/images/example.jpg)
```

- 파일 첫 줄의 `#`는 페이지 제목입니다. 한 페이지에 하나만 둡니다.
- `---`는 구역을 나눕니다. 구분선을 화면에도 표시하려면 바로 다음 줄에 `{: .section-divider}`를 추가합니다. 구역 안의 사진은 본문 옆에 자동 배치됩니다. 모바일에서는 세로로 쌓입니다.
- 논문은 [content/publications.md](content/publications.md)의 목록 맨 위에 `- 저자, "논문 제목", 학술지, 연도. [[LINK]](https://doi.org/...)` 형식으로 추가하면 됩니다. 연도별 제목은 사용하지 않습니다.
- 저자 이름은 기존 표기와 통일합니다: `MinKyu Song`, `Habib Khan`, `M. Talha Usman`, `JaKeoung Koo`. 제목에 직접 링크를 걸지 않고 서지정보 뒤에 `[LINK]`, `[PDF]`, `[CODE]`로 분리합니다.
- 논문 일부의 `<span class="method">...</span>` / `<span class="domain">...</span>`은 기존 빨강·파랑 강조색입니다. 새 논문에는 일반 Markdown만 써도 됩니다.
- 사진은 GitHub의 `assets/images/`에 **Add file → Upload files**로 올린 다음, Markdown에서 `../assets/images/파일명`으로 연결합니다. 사진 파일도 저장·배포되어야 표시됩니다.
- Director의 배너 사진 뒤에 있는 `{.banner}`는 배너 표시 옵션입니다.

내용 파일은 공통 디자인을 사용합니다. 세부 간격·글꼴·최대 너비는 [assets/style.css](assets/style.css)에서 바꿉니다. 현재 본문과 메뉴의 최대 너비는 `--content-width: 1040px`이며, 넓은 화면에서는 연구실 이름 왼쪽·메뉴 오른쪽을 한 줄로 배치하고, 작은 화면에서는 가운데로 모아 줄바꿈합니다.

## 로컬 개발

Python 3.12를 사용합니다. 기존 체크아웃을 그대로 사용하세요. 각 Cloud 작업은 이미 격리되어 있으므로 명시적으로 요청하지 않은 Git worktree는 만들지 않습니다.

```sh
cd /workspace/jakeoung.github.io
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests
.venv/bin/python scripts/build_site.py
python3 -m http.server 3000 --bind 0.0.0.0 --directory _site
```

Markdown을 수정한 뒤에는 `.venv/bin/python scripts/build_site.py`를 다시 실행하고 브라우저를 새로고침합니다. 포트 3000에 다른 서비스가 있으면 해당 서비스를 중단하지 말고 다른 포트를 사용합니다. `.venv/`와 `_site/`는 Git에 저장하지 않습니다.

## 배포

저장소 **Settings → Pages → Source**는 **GitHub Actions**로 설정합니다. `main`에 push하면 Python 의존성 설치 → 빌드 테스트 → Markdown 변환 → GitHub Pages 게시가 실행됩니다. HTML에는 별도 런타임·외부 스크립트·외부 폰트가 필요하지 않습니다.

빌드는 이미지나 내부 링크의 대상 파일이 없으면 실패합니다. 빌드·게시 결과는 Actions에서 확인하세요. 로컬 검증이나 push 성공만으로 실제 배포 성공이 확인되지는 않습니다.

## 화면 테마

상단의 작은 달·해 버튼을 누르면 밝은 모드와 어두운 모드가 전환됩니다. 선택은 브라우저에 저장되어 다른 페이지와 재방문에도 유지됩니다. 선택하기 전에는 운영체제 설정을 따릅니다. 밝은 화면은 따뜻한 회색 배경이며, 다크 모드에서도 원본 그림 색상은 유지됩니다.

## 이미지

Google Sites에서 가져온 사진·연구 그림 12개는 `assets/images/`에 보관되어 있습니다. 만료되는 Google 이미지 주소에는 의존하지 않습니다.

Home의 옛 이미지 대신, 사용자가 제공한 참고 구성을 바탕으로 테마에 맞춰 색상이 바뀌는 HTML 흐름도, 재구성한 투명 배경 캐릭터 그림(`home-characters.png`)을 사용합니다. 캐릭터 그림은 이미지 생성 도구로 제작했습니다. 가천대 공식 홈페이지가 이 환경의 요청을 방화벽에서 차단하여, 캐릭터 그림은 공식 사이트에서 내려받은 원본이 아닙니다. 향후 공식 원본이 있으면 Markdown의 이미지 경로를 바꿔 교체할 수 있습니다.
