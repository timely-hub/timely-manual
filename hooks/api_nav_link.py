"""유저 가이드 왼쪽 메뉴의 「타임리 에이전트」 바로 아래에 「API 연동 가이드」 링크 한 줄을 넣는다.

API 연동 가이드는 상단 탭이 없는 별도 섹션이다(mkdocs.yml nav 의 「API 연동 가이드」, 탭은 brand.css 에서 숨김).
그 섹션의 첫 페이지로 넘어가는 링크를 유저 가이드 메뉴에 넣어, 누르면 API 가이드 화면
(왼쪽 = API 메뉴, 오른쪽 = 목차)으로 이동하게 한다.
nav 설정에 상대 주소를 직접 적으면 --strict 빌드가 경고로 멈추므로 여기서 넣는다.
"""

from mkdocs.structure.nav import Link

USER_SECTION = "유저 가이드"
AFTER_PAGE = "user/getting-started/agents.md"
LINK_TITLE = "API 연동 가이드"
LINK_URL = "api/overview/"


def on_nav(nav, config, files):
    for section in nav.items:
        if getattr(section, "title", None) != USER_SECTION or not getattr(section, "children", None):
            continue
        for i, child in enumerate(section.children):
            if getattr(child, "file", None) is not None and child.file.src_uri == AFTER_PAGE:
                link = Link(LINK_TITLE, LINK_URL)
                link.parent = section
                section.children.insert(i + 1, link)
                return nav
    return nav
