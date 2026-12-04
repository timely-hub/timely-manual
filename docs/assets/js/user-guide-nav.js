// 가이드(어드민·유저) 좌측 사이드바를 펼쳐두고, 우측 목차 스타일을 적용하며,
// 현재 페이지의 본문 목차(TOC)는 좌측 사이드바에서 접어 둡니다.
function initializeGuideNav() {
  const path = window.location.pathname;
  const isUser = /\/user\/getting-started\//.test(path);
  const isAdmin = /\/admin\//.test(path);
  const isApi = path.indexOf("/api/") !== -1;
  if (!isUser && !isAdmin && !isApi) return;

  // 우측 목차 리듬 스타일(공용)
  document.body.classList.add("timely-guide");

  // 활성 가이드의 최상위 섹션 펼치기 (유저=__nav_2, 어드민=__nav_3)
  const guideId = isUser ? "__nav_2" : isAdmin ? "__nav_3" : "__nav_4"; // API 연동 가이드 = __nav_4 (탭 없는 섹션)
  const guide = document.getElementById(guideId);
  if (guide) {
    guide.checked = true;
    const submenu = guide.parentElement.querySelector(":scope > nav.md-nav");
    if (submenu) submenu.setAttribute("aria-expanded", "true");
  }

  if (isUser) {
    // 유저 가이드: '타임리 AI' 하위 그룹은 열림/닫힘 상태를 탭 내에서 기억
    const timelyAi = document.getElementById("__nav_2_2");
    if (timelyAi) {
      const stateKey = "timely:user-guide:ai-expanded:" +
        window.location.pathname.split("/user/getting-started/")[0];
      let expanded = false;
      try {
        expanded = window.sessionStorage.getItem(stateKey) === "true";
      } catch (_) {}
      // 지금 보고 있는 페이지가 이 그룹 안에 있으면 항상 펼침 (어드민 가이드와 동일)
      if (timelyAi.parentElement.querySelector("nav a.md-nav__link--active")) expanded = true;
      timelyAi.checked = expanded;
      const syncTimelyAi = function () {
        const submenu = timelyAi.parentElement.querySelector(":scope > nav.md-nav");
        if (submenu) submenu.setAttribute("aria-expanded", String(timelyAi.checked));
      };
      syncTimelyAi();
      if (timelyAi.dataset.navSyncAttached !== "true") {
        timelyAi.addEventListener("change", function () {
          try {
            window.sessionStorage.setItem(stateKey, String(timelyAi.checked));
          } catch (_) {}
          syncTimelyAi();
        });
        timelyAi.dataset.navSyncAttached = "true";
      }
    }
  } else if (isAdmin) {
    // 어드민 가이드: '시작하기' 하위 그룹은 기본 펼침
    const start = document.getElementById("__nav_3_1");
    if (start) {
      start.checked = true;
      const submenu = start.parentElement.querySelector(":scope > nav.md-nav");
      if (submenu) submenu.setAttribute("aria-expanded", "true");
    }
  }

  if (isApi) {
    // API 연동 가이드: 묶음 3개(시작하기·연동하기·레퍼런스)를 모두 펼쳐 둠
    ["__nav_4_1", "__nav_4_2", "__nav_4_3"].forEach(function (id) {
      const group = document.getElementById(id);
      if (!group) return;
      group.checked = true;
      const submenu = group.parentElement.querySelector(":scope > nav.md-nav");
      if (submenu) submenu.setAttribute("aria-expanded", "true");
    });
    // 탭이 숨겨져 있으므로, 들어온 곳인 '유저 가이드' 탭을 켜진 상태로 표시
    const userTab = document.querySelector(".md-tabs__list > .md-tabs__item:nth-child(2)");
    if (userTab) userTab.classList.add("md-tabs__item--active");
  }

  // 현재 페이지의 본문 목차는 좌측 사이드바에서 접어 둠
  const pageToc = document.getElementById("__toc");
  if (pageToc) {
    pageToc.checked = false;
    const submenu = pageToc.parentElement.querySelector(":scope > nav.md-nav");
    if (submenu) submenu.setAttribute("aria-expanded", "false");
  }
}

document.addEventListener("DOMContentLoaded", initializeGuideNav);
window.addEventListener("pageshow", initializeGuideNav);
