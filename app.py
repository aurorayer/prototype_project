```python
from datetime import datetime, timedelta
import html
import streamlit as st
import streamlit.components.v1 as components

# -----------------------------------------------------------------------------
# 1. 페이지 기본 설정
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="공지 & 게시판 | Modern Board",
    page_icon="📌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# -----------------------------------------------------------------------------
# 2. 디폴트 데이터 (나중에 이 부분의 내용을 수정하여 사용하세요)
# -----------------------------------------------------------------------------
DEFAULT_UPDATES = [
    {
        "id": "upd-1",
        "tag": "NEW",
        "tag_color": "indigo",
        "title": "웹페이지 v1.0 기본 템플릿 오픈",
        "summary": "모던한 UI, Pretendard 폰트, 부드러운 페이드인 동적 효과가 적용된 기본 게시판이 개설되었습니다.",
        "author": "관리자",
        "updated_at": (datetime.now() - timedelta(minutes=25)).strftime("%Y-%m-%d %H:%M"),
    },
    {
        "id": "upd-2",
        "tag": "UPDATE",
        "tag_color": "emerald",
        "title": "최신 갱신 내역 타임라인 모듈 추가",
        "summary": "상단 대시보드에서 최근 변경 사항과 공지 요약을 한눈에 확인할 수 있습니다.",
        "author": "운영팀",
        "updated_at": (datetime.now() - timedelta(hours=3)).strftime("%Y-%m-%d %H:%M"),
    },
    {
        "id": "upd-3",
        "tag": "NOTICE",
        "tag_color": "amber",
        "title": "게시물 데이터 편집 가이드 안내",
        "summary": "app.py 상단의 DEFAULT_UPDATES 및 DEFAULT_POSTS 리스트를 수정하면 기본 콘텐츠를 손쉽게 바꿀 수 있습니다.",
        "author": "관리자",
        "updated_at": (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d %H:%M"),
    },
]

DEFAULT_POSTS = [
    {
        "id": 104,
        "category": "공지사항",
        "pinned": True,
        "title": "[필독] 게시판 이용 안내 및 기본 템플릿 사용법",
        "content": (
            "안녕하세요! 본 페이지는 Streamlit으로 제작된 모던 게시판 기본 템플릿입니다.\n\n"
            "• 상단의 '최신 갱신 내용' 영역에서 최근 업데이트 내역을 빠르게 확인할 수 있습니다.\n"
            "• 우측 상단 또는 하단의 '새 글 작성' 버튼을 통해 테스트 게시물을 등록할 수 있습니다.\n"
            "• 영구적인 기본 게시물 수정은 app.py 파일 상단의 DEFAULT_POSTS 딕셔너리를 편집해 주세요."
        ),
        "author": "관리자",
        "created_at": (datetime.now() - timedelta(hours=2)).strftime("%Y-%m-%d %H:%M"),
        "views": 128,
    },
    {
        "id": 103,
        "category": "업데이트",
        "pinned": False,
        "title": "디자인 시스템 및 동적 애니메이션 적용 완료",
        "content": (
            "Pretendard 웹폰트와 슬레이트 기반의 모던 컬러 팔레트를 적용했습니다.\n\n"
            "페이지 진입 시 요소들이 순차적으로 서서히 나타나는(Fade-in & Slide-up) 효과와 "
            "카드 호버 인터랙션이 JavaScript 및 CSS 애니메이션으로 구현되어 있습니다."
        ),
        "author": "디자인팀",
        "created_at": (datetime.now() - timedelta(hours=6)).strftime("%Y-%m-%d %H:%M"),
        "views": 84,
    },
    {
        "id": 102,
        "category": "자료실",
        "pinned": False,
        "title": "2026년 4분기 운영 일정 및 체크리스트 (샘플)",
        "content": (
            "샘플 자료실 게시물입니다. 향후 회의록, 배포 노트, 참고 링크 등을 정리하는 공간으로 활용해 보세요.\n\n"
            "1. 주간 정기 업데이트: 매주 월요일 09:00\n"
            "2. 백업 및 점검: 매월 마지막 주 금요일"
        ),
        "author": "운영팀",
        "created_at": (datetime.now() - timedelta(days=1, hours=4)).strftime("%Y-%m-%d %H:%M"),
        "views": 57,
    },
    {
        "id": 101,
        "category": "자유게시판",
        "pinned": False,
        "title": "첫 번째 테스트 게시글입니다.",
        "content": (
            "자유롭게 의견을 남기거나 아이디어를 공유하는 공간입니다.\n"
            "카테고리 필터와 검색창을 이용해 원하는 게시글만 빠르게 찾아볼 수 있습니다."
        ),
        "author": "홍길동",
        "created_at": (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d %H:%M"),
        "views": 42,
    },
]

# -----------------------------------------------------------------------------
# 3. 세션 상태 초기화
# -----------------------------------------------------------------------------
if "posts" not in st.session_state:
    st.session_state.posts = [post.copy() for post in DEFAULT_POSTS]
if "updates" not in st.session_state:
    st.session_state.updates = [upd.copy() for upd in DEFAULT_UPDATES]
if "selected_post_id" not in st.session_state:
    st.session_state.selected_post_id = st.session_state.posts[0]["id"] if st.session_state.posts else None
if "show_write_form" not in st.session_state:
    st.session_state.show_write_form = False

# -----------------------------------------------------------------------------
# 4. 모던 디자인 CSS + 폰트(Pretendard, Inter) + 초기 진입 애니메이션
# -----------------------------------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css');
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    :root {
        --bg-page: #f8fafc;
        --bg-card: #ffffff;
        --text-primary: #0f172a;
        --text-secondary: #475569;
        --text-muted: #64748b;
        --border-subtle: rgba(15, 23, 42, 0.08);
        --accent: #4f46e5;
        --accent-soft: #eef2ff;
        --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04);
        --shadow-md: 0 8px 24px -4px rgba(15, 23, 42, 0.06), 0 2px 6px -1px rgba(15, 23, 42, 0.04);
    }

    html, body, [class*="css"], .stApp {
        font-family: 'Pretendard', 'Inter', -apple-system, BlinkMacSystemFont, system-ui, sans-serif !important;
        background-color: var(--bg-page);
        color: var(--text-primary);
    }

    /* 불필요한 기본 Streamlit 크롬 정리 */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header[data-testid="stHeader"] {
        background: rgba(248, 250, 252, 0.75);
        backdrop-filter: blur(10px);
    }

    .block-container {
        max-width: 1180px;
        padding-top: 2.2rem;
        padding-bottom: 4rem;
    }

    /* CSS 기본 페이드인 키프레임 (JS 보조와 함께 동작) */
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(18px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }

    .fade-in-hero {
        animation: fadeInUp 0.75s cubic-bezier(0.16, 1, 0.3, 1) forwards;
    }

    .fade-in-delay-1 {
        opacity: 0;
        animation: fadeInUp 0.75s cubic-bezier(0.16, 1, 0.3, 1) 0.12s forwards;
    }

    .fade-in-delay-2 {
        opacity: 0;
        animation: fadeInUp 0.75s cubic-bezier(0.16, 1, 0.3, 1) 0.24s forwards;
    }

    /* JS Scroll Reveal 대상 클래스 */
    .js-reveal {
        opacity: 0;
        transform: translateY(16px);
        transition: opacity 0.65s cubic-bezier(0.16, 1, 0.3, 1),
                    transform 0.65s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .js-reveal.is-visible {
        opacity: 1;
        transform: translateY(0);
    }

    /* 히어로 헤더 */
    .hero-banner {
        background: linear-gradient(135deg, #ffffff 0%, #f1f5f9 100%);
        border: 1px solid var(--border-subtle);
        border-radius: 20px;
        padding: 28px 32px;
        margin-bottom: 24px;
        box-shadow: var(--shadow-sm);
        position: relative;
        overflow: hidden;
    }
    .hero-banner::after {
        content: "";
        position: absolute;
        top: -40px;
        right: -40px;
        width: 200px;
        height: 200px;
        background: radial-gradient(circle, rgba(79, 70, 229, 0.10) 0%, rgba(79, 70, 229, 0) 70%);
        pointer-events: none;
    }
    .hero-eyebrow {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.04em;
        color: var(--accent);
        background: var(--accent-soft);
        padding: 4px 10px;
        border-radius: 999px;
        margin-bottom: 10px;
    }
    .hero-title {
        font-size: 28px;
        font-weight: 700;
        letter-spacing: -0.025em;
        color: var(--text-primary);
        margin: 0 0 6px 0;
        line-height: 1.25;
    }
    .hero-subtitle {
        font-size: 15px;
        color: var(--text-secondary);
        margin: 0;
        line-height: 1.5;
    }

    /* 섹션 타이틀 */
    .section-header {
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin: 8px 0 14px 0;
    }
    .section-title {
        font-size: 18px;
        font-weight: 700;
        letter-spacing: -0.015em;
        color: var(--text-primary);
        margin: 0;
    }
    .section-caption {
        font-size: 13px;
        color: var(--text-muted);
    }

    /* 최신 갱신 카드 */
    .update-card {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 16px;
        padding: 18px 20px;
        height: 100%;
        box-shadow: var(--shadow-sm);
        transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    }
    .update-card:hover {
        transform: translateY(-4px);
        box-shadow: var(--shadow-md);
        border-color: rgba(79, 70, 229, 0.25);
    }
    .badge {
        display: inline-block;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.04em;
        padding: 3px 8px;
        border-radius: 6px;
        margin-bottom: 10px;
    }
    .badge-indigo { background: #eef2ff; color: #4338ca; }
    .badge-emerald { background: #ecfdf5; color: #047857; }
    .badge-amber { background: #fffbeb; color: #b45309; }
    .badge-slate { background: #f1f5f9; color: #334155; }

    .update-title {
        font-size: 15px;
        font-weight: 600;
        color: var(--text-primary);
        margin: 0 0 6px 0;
        line-height: 1.4;
    }
    .update-summary {
        font-size: 13.5px;
        color: var(--text-secondary);
        margin: 0 0 14px 0;
        line-height: 1.55;
    }
    .update-meta {
        font-size: 12px;
        color: var(--text-muted);
        display: flex;
        justify-content: space-between;
        border-top: 1px solid rgba(15, 23, 42, 0.05);
        padding-top: 10px;
    }

    /* 게시글 상세 카드 */
    .detail-card {
        background: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-radius: 18px;
        padding: 26px 28px;
        box-shadow: var(--shadow-sm);
    }
    .detail-title {
        font-size: 21px;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: var(--text-primary);
        margin: 8px 0 12px 0;
        line-height: 1.35;
    }
    .detail-meta {
        font-size: 13px;
        color: var(--text-muted);
        padding-bottom: 16px;
        margin-bottom: 18px;
        border-bottom: 1px solid var(--border-subtle);
        display: flex;
        gap: 16px;
        flex-wrap: wrap;
    }
    .detail-body {
        font-size: 15px;
        color: #1e293b;
        line-height: 1.75;
        white-space: pre-wrap;
    }

    /* Streamlit 버튼 스타일 다듬기 */
    div.stButton > button {
        border-radius: 10px;
        font-weight: 500;
        border: 1px solid var(--border-subtle);
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        border-color: var(--accent);
        color: var(--accent);
        transform: translateY(-1px);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# 5. JavaScript 동적 효과 (페이지 진입 시 서서히 나타남 + 스크롤 리빌)
# -----------------------------------------------------------------------------
components.html(
    """
    <script>
    (function () {
        function initAnimations() {
            try {
                const doc = window.parent.document;

                // 주요 블록들을 순차적으로 서서히 나타나게 처리
                const targets = doc.querySelectorAll(
                    '.update-card, .detail-card, div[data-testid="stVerticalBlock"] > div[data-testid="element-container"]'
                );

                targets.forEach((el, idx) => {
                    if (el.dataset.animated === "true") return;
                    el.dataset.animated = "true";

                    el.style.opacity = "0";
                    el.style.transform = "translateY(14px)";
                    el.style.transition =
                        "opacity 0.65s cubic-bezier(0.16, 1, 0.3, 1), transform 0.65s cubic-bezier(0.16, 1, 0.3, 1)";

                    const delay = Math.min(idx * 45, 450);
                    setTimeout(() => {
                        el.style.opacity = "1";
                        el.style.transform = "translateY(0)";
                    }, delay + 60);
                });

                // 스크롤 시 추가 요소가 뷰포트에 들어오면 서서히 나타나도록 Observer 등록
                const observer = new IntersectionObserver(
                    (entries) => {
                        entries.forEach((entry) => {
                            if (entry.isIntersecting) {
                                entry.target.classList.add("is-visible");
                                observer.unobserve(entry.target);
                            }
                        });
                    },
                    { threshold: 0.08 }
                );

                doc.querySelectorAll(".js-reveal").forEach((el) => observer.observe(el));
            } catch (e) {
                // 크로스 오리진 환경에서도 CSS keyframes가 fallback으로 동작함
            }
        }

        if (document.readyState === "complete") {
            initAnimations();
        } else {
            window.addEventListener("load", initAnimations);
        }
        setTimeout(initAnimations, 150);
    })();
    </script>
    """,
    height=0,
)

# -----------------------------------------------------------------------------
# 6. 상단 히어로 배너
# -----------------------------------------------------------------------------
st.markdown(
    f"""
    <div class="hero-banner fade-in-hero">
        <div class="hero-eyebrow">● LIVE BOARD &amp; CHANGELOG</div>
        <h1 class="hero-title">프로젝트 게시판 &amp; 최신 갱신 내역</h1>
        <p class="hero-subtitle">
            새로운 업데이트 소식과 공지사항, 자유로운 게시물을 한곳에서 확인하세요.
            &nbsp;|&nbsp; 마지막 확인: {datetime.now().strftime("%Y-%m-%d %H:%M")}
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# -----------------------------------------------------------------------------
# 7. 최신 갱신 내용 섹션
# -----------------------------------------------------------------------------
st.markdown(
    """
    <div class="section-header fade-in-delay-1">
        <h2 class="section-title">최신 갱신 내용</h2>
        <span class="section-caption">최근 등록·수정된 주요 변경 사항</span>
    </div>
    """,
    unsafe_allow_html=True,
)

update_cols = st.columns(3, gap="medium")
for idx, upd in enumerate(st.session_state.updates[:3]):
    badge_cls = f"badge-{upd.get('tag_color', 'indigo')}"
    with update_cols[idx]:
        st.markdown(
            f"""
            <div class="update-card fade-in-delay-1">
                <span class="badge {badge_cls}">{html.escape(upd['tag'])}</span>
                <div class="update-title">{html.escape(upd['title'])}</div>
                <p class="update-summary">{html.escape(upd['summary'])}</p>
                <div class="update-meta">
                    <span>{html.escape(upd['author'])}</span>
                    <span>{html.escape(upd['updated_at'])}</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

st.markdown("<div style='height: 28px;'></div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 8. 게시판 컨트롤 바 (검색 / 카테고리 / 새 글 작성 토글)
# -----------------------------------------------------------------------------
header_left, header_right = st.columns([3, 1])
with header_left:
    st.markdown(
        """
        <div class="section-header fade-in-delay-2" style="margin-bottom: 6px;">
            <h2 class="section-title">게시판</h2>
        </div>
        """,
        unsafe_allow_html=True,
    )
with header_right:
    if st.button(
        "✕ 작성 닫기" if st.session_state.show_write_form else "＋ 새 글 작성",
        use_container_width=True,
        type="primary" if not st.session_state.show_write_form else "secondary",
    ):
        st.session_state.show_write_form = not st.session_state.show_write_form
        st.rerun()

# 새 글 작성 폼
if st.session_state.show_write_form:
    with st.container(border=True):
        st.subheader("새 게시글 등록")
        with st.form("new_post_form", clear_on_submit=True):
            c1, c2, c3 = st.columns([1.2, 2.5, 1])
            new_category = c1.selectbox("카테고리", ["공지사항", "업데이트", "자료실", "자유게시판"])
            new_title = c2.text_input("제목", placeholder="게시글 제목을 입력하세요")
            new_author = c3.text_input("작성자", value="관리자")
            new_content = st.text_area("내용", height=140, placeholder="게시할 내용을 입력하세요")
            add_to_updates = st.checkbox("상단 '최신 갱신 내용'에도 함께 표시", value=True)
            submitted = st.form_submit_button("등록하기", type="primary")

            if submitted:
                if not new_title.strip() or not new_content.strip():
                    st.warning("제목과 내용을 모두 입력해 주세요.")
                else:
                    next_id = max((p["id"] for p in st.session_state.posts), default=100) + 1
                    now_str = datetime.now().strftime("%Y-%m-%d %H:%M")
                    new_post = {
                        "id": next_id,
                        "category": new_category,
                        "pinned": False,
                        "title": new_title.strip(),
                        "content": new_content.strip(),
                        "author": new_author.strip() or "익명",
                        "created_at": now_str,
                        "views": 1,
                    }
                    st.session_state.posts.insert(0, new_post)
                    st.session_state.selected_post_id = next_id

                    if add_to_updates:
                        st.session_state.updates.insert(
                            0,
                            {
                                "id": f"upd-{next_id}",
                                "tag": "NEW",
                                "tag_color": "indigo",
                                "title": new_title.strip(),
                                "summary": (
                                    new_content.strip()[:72] + "..."
                                    if len(new_content.strip()) > 72
                                    else new_content.strip()
                                ),
                                "author": new_author.strip() or "익명",
                                "updated_at": now_str,
                            },
                        )
                    st.session_state.show_write_form = False
                    st.rerun()

# 검색 및 필터
filter_c1, filter_c2, filter_c3 = st.columns([2.2, 1.2, 1])
with filter_c1:
    search_query = st.text_input(
        "검색",
        placeholder="제목, 내용, 작성자로 검색...",
        label_visibility="collapsed",
    )
with filter_c2:
    selected_category = st.selectbox(
        "카테고리",
        ["전체", "공지사항", "업데이트", "자료실", "자유게시판"],
        label_visibility="collapsed",
    )
with filter_c3:
    sort_option = st.selectbox(
        "정렬",
        ["최신순", "조회순"],
        label_visibility="collapsed",
    )

# 필터링 적용
filtered_posts = st.session_state.posts
if selected_category != "전체":
    filtered_posts = [p for p in filtered_posts if p["category"] == selected_category]
if search_query.strip():
    q = search_query.strip().lower()
    filtered_posts = [
        p
        for p in filtered_posts
        if q in p["title"].lower() or q in p["content"].lower() or q in p["author"].lower()
    ]

if sort_option == "조회순":
    filtered_posts = sorted(filtered_posts, key=lambda x: (x["pinned"], x["views"]), reverse=True)
else:
    filtered_posts = sorted(filtered_posts, key=lambda x: (x["pinned"], x["id"]), reverse=True)

# -----------------------------------------------------------------------------
# 9. 게시판 목록 (좌측) + 게시글 상세 보기 (우측)
# -----------------------------------------------------------------------------
list_col, detail_col = st.columns([1.15, 1.35], gap="large")

with list_col:
    st.caption(f"총 {len(filtered_posts)}개의 게시물")
    if not filtered_posts:
        st.info("조건에 맞는 게시물이 없습니다.")
    else:
        for post in filtered_posts:
            is_selected = post["id"] == st.session_state.selected_post_id
            pin_prefix = "📌 " if post["pinned"] else ""
            label = f"{pin_prefix}[{post['category']}] {post['title']}"
            meta_line = f"{post['author']} · {post['created_at']} · 조회 {post['views']}"

            with st.container(border=True):
                btn_type = "primary" if is_selected else "secondary"
                if st.button(label, key=f"post_btn_{post['id']}", use_container_width=True, type=btn_type):
                    post["views"] += 1
                    st.session_state.selected_post_id = post["id"]
                    st.rerun()
                st.caption(meta_line)

with detail_col:
    selected_post = next(
        (p for p in st.session_state.posts if p["id"] == st.session_state.selected_post_id),
        filtered_posts[0] if filtered_posts else None,
    )

    if selected_post:
        cat_badge_map = {
            "공지사항": "badge-amber",
            "업데이트": "badge-emerald",
            "자료실": "badge-indigo",
            "자유게시판": "badge-slate",
        }
        cat_badge = cat_badge_map.get(selected_post["category"], "badge-slate")
        st.markdown(
            f"""
            <div class="detail-card js-reveal is-visible">
                <span class="badge {cat_badge}">{html.escape(selected_post['category'])}</span>
                <h3 class="detail-title">{html.escape(selected_post['title'])}</h3>
                <div class="detail-meta">
                    <span>작성자: <strong>{html.escape(selected_post['author'])}</strong></span>
                    <span>작성일: {html.escape(selected_post['created_at'])}</span>
                    <span>조회수: {selected_post['views']}</span>
                </div>
                <div class="detail-body">{html.escape(selected_post['content'])}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    else:
        st.info("왼쪽 목록에서 게시물을 선택하면 상세 내용이 표시됩니다.")
```
