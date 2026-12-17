# -*- coding: utf-8 -*-
"""Figures for chapters 4~5 and the tool map"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw, ImageFont
from figlib import *

OUT = os.path.join(os.path.dirname(__file__), "images")
B = "/workspace/browser/"
FOOT = "대치명인학원 백마캠퍼스 · 네이버 SEO·AEO·GEO 실전 지침서"


def exec_body(draw_fn, w, h):
    im, d = mock_canvas(w, h)
    set_img(im)
    draw_fn(d, w, h)
    return im


# ---------------------------------------------------------------- F11 플레이스 실제
def f11():
    im = load(B + "f16-place-2026-12-18-003546.png", width=1500)
    d = ImageDraw.Draw(im)
    s = 1500 / 1920.0
    def S(b): return tuple(int(v * s) for v in b)
    mark(d, S((70, 118, 450, 190)), 1, BLUE, badge_xy=(int(60*s), int(116*s)))
    mark(d, S((70, 530, 450, 570)), 2, RED, badge_xy=(int(60*s), int(528*s)))
    mark(d, S((70, 718, 300, 752)), 3, RED, badge_xy=(int(60*s), int(716*s)))
    mark(d, S((70, 800, 330, 838)), 4, BLUE, badge_xy=(int(60*s), int(798*s)))
    mark(d, S((70, 676, 330, 706)), 5, BLUE, badge_xy=(int(60*s), int(674*s)))
    mark(d, S((70, 580, 450, 650)), 6, BLUE, badge_xy=(int(60*s), int(578*s)))
    mark(d, S((1136, 440, 1214, 512)), 7, RED, badge_xy=(int(1130*s), int(438*s)))
    return build(os.path.join(OUT, "fig11-place.png"),
                 "네이버 지도·플레이스 — 학부모가 도달하는 마지막 화면", "4장 · 그림 11", im,
                 [(1, BLUE, "업체명·업종·리뷰 수가 한 줄에 보입니다. 리뷰 2,315개 중 블로그 리뷰가 2,082개 — 이미 큰 자산입니다."),
                  (2, RED, "탭이 홈·소식·리뷰·사진·정보로 나뉩니다. ‘소식’에 블로그 글을 연결하면 플레이스 안에서도 우리 글이 읽힙니다."),
                  (3, RED, "전화번호. 스마트콜(0507 번호)을 켜면 이 버튼으로 걸려온 수가 통계로 남습니다."),
                  (4, BLUE, "홈페이지가 리틀리(litt.ly/myungin_baekma)로 연결돼 있습니다. 여기 링크에 UTM 꼬리표를 붙이면 유입을 셀 수 있습니다(그림 20)."),
                  (5, BLUE, "영업시간·주소·주차 같은 ‘정보의 충실성’은 플레이스 순위 4요소 중 하나입니다."),
                  (6, BLUE, "찾아가는 길이 글자로 있습니다(백마학원가 마두성당 건너편 노브랜드 건물 4층). 학부모가 실제로 찾는 정보입니다."),
                  (7, RED, "지도 위 핀. 주변에 백석고·백마고·정발고·백신고가 몰려 있어 ‘동네+과목’ 검색에서 거리 요소가 유리합니다.")],
                 FOOT, source="출처: map.naver.com ‘대치명인학원 백마캠퍼스’ 플레이스 화면 캡처 (2026-12-18, 로그인 없이 열람)")


# ---------------------------------------------------------------- F12 스마트플레이스 관리자 도해
def f12():
    W, H = 1500, 700
    def draw(d, w, h):
        R = {}
        rr(d, (30, 16, 1470, 684), r=14, fill=(255, 255, 255), outline=(205, 212, 222), width=2)
        d.rectangle([30, 16, 1470, 64], fill=(3, 178, 108))
        d.text((52, 30), "네이버 스마트플레이스 사업주센터 (new.smartplace.naver.com)", font=F(18, "xb"), fill=(255, 255, 255))
        d.text((1300, 30), "로그인 필요", font=F(15, "sb"), fill=(230, 255, 245))
        menu = ["홈", "업체정보", "소식", "리뷰", "예약·주문", "통계", "스마트콜"]
        y = 90
        for m in menu:
            on = m == "업체정보"
            if on:
                rr(d, (48, y - 6, 250, y + 28), r=8, fill=(232, 245, 241))
            d.text((64, y), m, font=F(17, "sb" if on else "r"), fill=TEAL if on else INK2)
            R[m] = (48, y - 6, 250, y + 28)
            y += 42
        # main
        d.text((290, 86), "업체정보 관리", font=F(21, "xb"), fill=INK)
        fields = [("업체명", "대치명인학원 백마캠퍼스"), ("업종", "입시·보습학원 > 입시교육"),
                  ("대표키워드", "일산학원 · 백마학원 · 백석고학원 · 고양국제고"), ("업체 소개", "국어·영어·수학·탐구·논술 전 과목 …"),
                  ("전화번호", "031-903-1231  (스마트콜 ON)"), ("영업시간", "13:00 ~ 22:00")]
        y = 126
        for k, v in fields:
            d.text((290, y), k, font=F(15, "sb"), fill=MUTED)
            rr(d, (400, y - 6, 1000, y + 26), r=6, fill=(250, 251, 252), outline=(220, 226, 234), width=1)
            d.text((412, y), v, font=F(15, "r"), fill=INK)
            R[k] = (400, y - 6, 1000, y + 26)
            y += 46
        # right: 소식 + 리뷰
        rr(d, (1030, 86, 1440, 330), r=10, fill=(250, 251, 252), outline=(214, 220, 228), width=2)
        d.text((1046, 96), "소식 — 주 1회", font=F(16, "xb"), fill=INK)
        rr(d, (1046, 126, 1424, 300), r=8, fill=(255, 255, 255), outline=(214, 220, 228))
        d.text((1058, 136), "제목: [백석고1 수학] 기말 분석 요약", font=F(14, "sb"), fill=INK)
        for i in range(4):
            d.line([(1058, 168 + i * 22), (1412, 168 + i * 22)], fill=(232, 236, 242), width=5)
        d.text((1058, 262), "+ 블로그 글 링크 붙이기", font=F(13, "sb"), fill=BLUE)
        rr(d, (1030, 344, 1440, 470), r=10, fill=(250, 251, 252), outline=(214, 220, 228), width=2)
        d.text((1046, 354), "리뷰 — 답글", font=F(16, "xb"), fill=INK)
        d.text((1046, 384), "“○○학원 다녀보신 분…” ★5", font=F(14, "r"), fill=INK2)
        d.text((1046, 410), "→ 답글: 감사합니다. 2학기 기말 분석 글도", font=F(13, "r"), fill=(0, 120, 108))
        d.text((1046, 432), "    올려 두었습니다. (링크)", font=F(13, "r"), fill=(0, 120, 108))
        rr(d, (1030, 484, 1440, 660), r=10, fill=(255, 249, 235), outline=(226, 190, 120), width=2)
        d.text((1046, 494), "순위 4요소 (네이버 공식)", font=F(15, "xb"), fill=(120, 88, 20))
        for i, t in enumerate(["유사도 — 업체명·업종·대표키워드",
                               "인기도 — 찾기·저장·방문",
                               "거리 — 바꿀 수 없음(지역 검색어로 대응)",
                               "정보 충실성 — 시간·사진·메뉴·소식"]):
            d.text((1046, 522 + i * 26), "· " + t, font=F(14, "r"), fill=(120, 88, 20))
        d.text((1046, 630), "※ 대가성·허위 리뷰는 1회 적발로 업체 제재", font=F(13, "sb"), fill=RED)
        def bxy(name, side="l"):
            r = R[name]
            return (r[0] - 2, r[1] - 2) if side == "l" else (r[2] + 2, r[1] - 2)
        mark(d, R["업체정보"], 1, RED, badge_xy=bxy("업체정보", "r"), r=14)
        mark(d, R["대표키워드"], 2, RED, badge_xy=bxy("대표키워드", "r"), r=14)
        mark(d, R["전화번호"], 3, RED, badge_xy=bxy("전화번호", "r"), r=14)
        mark(d, (1030, 86, 1440, 330), 4, RED, badge_xy=(1440, 84), r=14)
        mark(d, (1030, 344, 1440, 470), 5, BLUE, badge_xy=(1440, 342), r=14)
        mark(d, R["예약·주문"], 6, RED, badge_xy=bxy("예약·주문", "r"), r=14)
        d.text((290, 640), "예약·주문 → 네이버 예약: ‘입학 상담 예약(무료 30분)’ 상품을 만들면 예약 수가 숫자로 남습니다.", font=F(14, "r"), fill=INK2)
    body = exec_body(draw, W, H)
    return build(os.path.join(OUT, "fig12-place-admin.png"),
                 "스마트플레이스 사업주센터 — 정보·소식·리뷰·스마트콜 위치 (로그인 필요)", "4장 · 그림 12 · 관리자 화면 도해", body,
                 [(1, RED, "왼쪽 메뉴 ‘업체정보’. 여기서 대표키워드·소개·전화·영업시간을 고칩니다. 이 값들이 유사도와 정보 충실성에 직접 닿습니다."),
                  (2, RED, "대표키워드: ‘일산학원·백마학원·백석고학원’처럼 지역+학교 조합. 업체명·업종·대표키워드에 들어 있는 단어로 검색 노출이 이뤄집니다."),
                  (3, RED, "전화번호 옆 스마트콜을 켜면 0507 번호가 발급되고, 이 번호로 걸려온 수가 통계에 남습니다. 기존 대표번호는 착신 전환으로 그대로 받습니다."),
                  (4, RED, "소식: 주 1회. 학교 허브글·시간표·설명회 요약 + 블로그 링크. 플레이스 안에서 우리 글로 들어오는 통로입니다."),
                  (5, BLUE, "리뷰 답글: 실제 다녀간 학부모의 리뷰에만 답합니다. 답글에 블로그 링크를 붙이면 리뷰가 글 유입으로 이어집니다."),
                  (6, RED, "예약·주문 → 네이버 예약: ‘입학 상담 예약’을 만들면 상담이 숫자로 남습니다(문제 8의 측정과 연결).")],
                 FOOT + " · 로그인 후에만 보이는 화면이라 도해로 대신합니다. 하단의 4요소는 네이버 스마트플레이스 사업주 고객센터 ‘플레이스 업체 검색 순위 알고리즘 안내’ 원문 기준입니다.")


# ---------------------------------------------------------------- F13 서치어드바이저 실제
def f13():
    im = load(B + "f12-searchadvisor-2026-12-18-003446.png", width=1500)
    d = ImageDraw.Draw(im)
    s = 1500 / 1920.0
    def S(b): return tuple(int(v * s) for v in b)
    mark(d, S((1070, 16, 1242, 54)), 1, RED)
    mark(d, S((1246, 16, 1384, 54)), 2, RED)
    mark(d, S((1414, 24, 1458, 50)), 3, BLUE)
    mark(d, S((418, 88, 1180, 112)), 4, BLUE)
    mark(d, S((436, 374, 952, 428)), 5, BLUE)
    return build(os.path.join(OUT, "fig13-searchadvisor.png"),
                 "네이버 서치어드바이저 — ‘무엇을 요구하는가’를 파는 공식 문서", "4장 · 그림 13", im,
                 [(1, RED, "웹마스터 가이드: 로그인 없이 읽을 수 있는 공식 기준서입니다. 로봇 수집, 제목·대체텍스트, 콘텐츠 작성 5원칙이 모두 여기 있습니다."),
                  (2, RED, "웹마스터 도구: 사이트 소유 확인 후 쓰는 진단 도구. 티스토리·홈페이지처럼 ‘내 도메인’이 있어야 등록됩니다(네이버 블로그는 대상 아님)."),
                  (3, BLUE, "로그인: 네이버 아이디. 사이트 등록과 사이트맵 제출은 로그인 후에만 됩니다."),
                  (4, BLUE, "상단 탭 구성: 홈 / 시작하기 / 진단하기 / 성장하기 / 지원 및 커뮤니케이션."),
                  (5, BLUE, "가이드 검색창: ‘대체텍스트’, ‘사이트맵’, ‘로봇’ 같은 단어로 바로 찾아 읽습니다.")],
                 FOOT, source="출처: searchadvisor.naver.com 실제 화면 캡처 (2026-12-18, 로그인 없이 열람)")


# ---------------------------------------------------------------- F14 웹마스터 도구 도해
def f14():
    W, H = 1500, 620
    def draw(d, w, h):
        R = {}
        rr(d, (30, 16, 1470, 604), r=14, fill=(255, 255, 255), outline=(205, 212, 222), width=2)
        d.rectangle([30, 16, 1470, 64], fill=(245, 246, 248))
        d.text((52, 28), "네이버 서치어드바이저 > 웹마스터 도구", font=F(18, "xb"), fill=INK)
        d.text((1230, 30), "네이버 로그인 필요", font=F(15, "sb"), fill=RED)
        menu = ["요약", "사이트", "사이트맵", "RSS 제출", "robots.txt", "수집 요청", "검색 노출"]
        y = 92
        for m in menu:
            on = m in ("사이트", "사이트맵")
            if on:
                rr(d, (48, y - 6, 220, y + 28), r=8, fill=(232, 245, 241))
            d.text((64, y), m, font=F(16, "sb" if on else "r"), fill=TEAL if on else INK2)
            R[m] = (48, y - 6, 220, y + 28)
            y += 40
        d.text((262, 88), "① 사이트 등록", font=F(18, "xb"), fill=INK)
        rr(d, (262, 120, 900, 164), r=8, fill=(250, 251, 252), outline=(214, 220, 228), width=2)
        d.text((276, 130), "https://baekma.tistory.com", font=F(17, "sb"), fill=INK)
        rr(d, (912, 120, 1010, 164), r=8, fill=(3, 178, 108))
        d.text((961, 142), "등록", font=F(16, "xb"), fill=(255, 255, 255), anchor="mm")
        R["등록"] = (912, 120, 1010, 164)
        d.text((262, 178), "소유 확인: HTML 파일 업로드 / 메타 태그 / DNS — 티스토리는 메타 태그가 가장 간단", font=F(14, "r"), fill=MUTED)
        d.text((262, 226), "② 사이트맵 · RSS 제출", font=F(18, "xb"), fill=INK)
        rows = [("사이트맵", "https://baekma.tistory.com/sitemap.xml"),
                ("RSS", "https://baekma.tistory.com/rss")]
        y = 258
        for k, v in rows:
            d.text((262, y + 6), k, font=F(15, "sb"), fill=MUTED)
            rr(d, (350, y, 900, y + 34), r=6, fill=(250, 251, 252), outline=(214, 220, 228), width=1)
            d.text((362, y + 7), v, font=F(14, "r"), fill=INK)
            rr(d, (912, y, 1010, y + 34), r=6, fill=(232, 245, 241), outline=(0, 150, 136), width=2)
            d.text((961, y + 17), "제출", font=F(14, "sb"), fill=(0, 110, 100), anchor="mm")
            R[k] = (912, y, 1010, y + 34)
            y += 46
        d.text((262, 360), "③ 결과 확인", font=F(18, "xb"), fill=INK)
        rr(d, (262, 392, 1010, 560), r=8, fill=(250, 251, 252), outline=(214, 220, 228), width=2)
        d.text((276, 404), "수집 요청 후 1~2일 안에 ‘수집’ 칸이 채워집니다. 색인이 되면 검색 노출 칸에 숫자가 잡힙니다.", font=F(14, "r"), fill=INK2)
        for i, (k, v) in enumerate([("사이트", "baekma.tistory.com"), ("등록일", "2026.12.19"), ("수집 문서", "128"), ("검색 노출", "1,204")]):
            d.text((276 + (i % 2) * 380, 440 + (i // 2) * 44), k, font=F(13, "sb"), fill=MUTED)
            d.text((276 + (i % 2) * 380, 462 + (i // 2) * 44), v, font=F(17, "xb"), fill=INK)
        rr(d, (1030, 88, 1440, 300), r=10, fill=(240, 248, 246), outline=(0, 150, 136), width=2)
        d.text((1046, 98), "왜 이 화면이 필요한가", font=F(15, "xb"), fill=(0, 100, 92))
        for i, t in enumerate(["네이버 블로그는 이미 네이버 안에 있어", "수집·색인 문제가 없습니다.", "", "티스토리·자체 홈페이지는 ‘내 도메인’이라",
                               "로봇이 찾아오도록 문을 열어 줘야 합니다.", "", "이 화면이 그 문이고, 열어 두면"]):
            d.text((1046, 128 + i * 21), t, font=F(13, "r"), fill=(0, 90, 82))
        d.text((1046, 296), "사이트맵 → 수집 → 색인으로 이어집니다.", font=F(13, "sb"), fill=(0, 90, 82))
        rr(d, (1030, 320, 1440, 470), r=10, fill=(252, 246, 246), outline=(226, 160, 160), width=2)
        d.text((1046, 330), "주의", font=F(15, "xb"), fill=RED)
        d.text((1046, 358), "· blog.naver.com 주소는 등록 대상이 아닙니다.", font=F(13, "r"), fill=(120, 50, 50))
        d.text((1046, 382), "· 네이버 블로그 통계는 Creator Advisor에서 봅니다.", font=F(13, "r"), fill=(120, 50, 50))
        d.text((1046, 406), "· 등록은 ‘수집 요청’일 뿐, 순위 보장이 아닙니다.", font=F(13, "r"), fill=(120, 50, 50))
        d.text((1046, 430), "· 사이트맵은 자동 갱신됩니다(티스토리).", font=F(13, "r"), fill=(120, 50, 50))
        rr(d, (1030, 490, 1440, 590), r=10, fill=(255, 249, 235), outline=(226, 190, 120), width=2)
        d.text((1046, 500), "네이버 공식: “수동 등록 방식이 아닌 자동으로", font=F(13, "sb"), fill=(120, 88, 20))
        d.text((1046, 522), "검색로봇이 웹사이트를 방문하여 웹문서를 수집”", font=F(13, "sb"), fill=(120, 88, 20))
        d.text((1046, 548), "— 서치어드바이저 홈 ‘STEP 1’ 안내", font=F(12, "r"), fill=(120, 88, 20))
        mark(d, R["사이트"], 1, RED, badge_xy=(224, R["사이트"][1]), r=14)
        mark(d, R["등록"], 2, RED, badge_xy=(1012, 118), r=14)
        mark(d, R["사이트맵"], 3, RED, badge_xy=(1012, R["사이트맵"][1]), r=14)
        mark(d, (262, 388, 1014, 564), 4, BLUE)
    body = exec_body(draw, W, H)
    return build(os.path.join(OUT, "fig14-wmt.png"),
                 "웹마스터 도구 — 사이트 등록·사이트맵·RSS 제출 순서 (로그인 필요)", "4장 · 그림 14 · 관리자 화면 도해", body,
                 [(1, RED, "왼쪽 ‘사이트’ 메뉴에서 도메인을 등록합니다. 주소는 http/https 중 실제 쓰는 쪽으로 하나만."),
                  (2, RED, "등록 버튼 → 소유 확인. 티스토리는 ‘HTML 메타 태그’를 스킨 편집 <head>에 붙이는 방식이 가장 빠릅니다."),
                  (3, RED, "사이트맵(…/sitemap.xml)과 RSS(…/rss)를 각각 제출합니다. 새 글 주소를 로봇이 빨리 알게 됩니다."),
                  (4, BLUE, "제출 결과는 ‘수집 요청 → 수집 → 색인’ 순서로 며칠에 걸쳐 채워집니다. 순위가 아니라 ‘문이 열렸는지’를 보는 화면입니다.")],
                 FOOT + " · 로그인 후 화면 도해.")


# ---------------------------------------------------------------- F15 티스토리 도해
def f15():
    W, H = 1500, 600
    def draw(d, w, h):
        R = {}
        rr(d, (30, 16, 1470, 584), r=14, fill=(255, 255, 255), outline=(205, 212, 222), width=2)
        d.rectangle([30, 16, 1470, 64], fill=(245, 246, 248))
        d.text((52, 28), "티스토리 글쓰기 (baekma.tistory.com)", font=F(18, "xb"), fill=INK)
        rr(d, (1290, 26, 1440, 58), r=6, fill=(255, 255, 255), outline=(180, 188, 200))
        d.text((1300, 34), "기본모드 ▾", font=F(15, "sb"), fill=INK2)
        R["mode"] = (1290, 26, 1440, 58)
        rr(d, (1250, 92, 1440, 140), r=8, fill=(250, 251, 252), outline=(180, 188, 200))
        for i, m in enumerate(["기본모드", "마크다운", "HTML"]):
            d.text((1266, 100 + i * 14), ("● " if m == "HTML" else "○ ") + m, font=F(13, "sb" if m == "HTML" else "r"), fill=TEAL if m == "HTML" else INK2)
        d.text((1256, 146), "↑ 모드 선택", font=F(13, "sb"), fill=RED)
        rr(d, (52, 84, 1230, 130), r=6, fill=(255, 255, 255), outline=(214, 220, 228))
        d.text((66, 96), "[백석고 수학 내신] 2026 백석고1 2학기 기말고사 분석", font=F(17, "sb"), fill=INK)
        # html editor
        rr(d, (52, 146, 1230, 550), r=8, fill=(40, 44, 52), outline=(30, 34, 40))
        lines = ['<h1>2026 백석고1 2학기 기말 수학 분석</h1>',
                 '<p>12월 11일 실시된 기말고사는 서술형 40%, 24문항이었습니다.</p>',
                 '<h2>백석고1 기말 수학, 얼마나 어려웠나요?</h2>',
                 '<table><caption>문항 구성</caption>',
                 '<tr><th>영역</th><th>문항</th><th>배점</th></tr>',
                 '<tr><td>공통수학2</td><td>18</td><td>74</td></tr></table>',
                 '<img src="…" alt="백석고1 기말 수학 문항 구성표">',
                 '<h2>다음 시험은 어떻게 준비하나요?</h2>']
        for i, ln in enumerate(lines):
            col = (140, 220, 180) if ln.startswith("<h") else (230, 232, 240)
            d.text((70, 160 + i * 26), ln, font=ImageFont.truetype("/usr/share/fonts/pickle-hwp/NotoSansMonoCJKkr-Regular.ttf", 17), fill=col)
        rr(d, (1250, 190, 1440, 420), r=10, fill=(240, 248, 246), outline=(0, 150, 136), width=2)
        d.text((1262, 200), "HTML 모드에서만", font=F(13, "xb"), fill=(0, 100, 92))
        for i, t in enumerate(["h2·h3 소제목 계층", "표(table) 그대로", "img alt=대체텍스트", "첫 문단 150자 요약"]):
            d.text((1262, 226 + i * 22), "· " + t, font=F(12, "r"), fill=(0, 90, 82))
        d.text((1250, 430), "네이버 블로그에는", font=F(13, "sb"), fill=RED)
        d.text((1250, 452), "없는 선택지입니다.", font=F(13, "sb"), fill=RED)
        d.text((52, 556), "같은 글을 옮길 때는 복사가 아니라 다시 씁니다. 2~3일 간격, 문장·예시·표를 새로 만들어 유사문서 판정을 피합니다.", font=F(14, "r"), fill=INK2)
        mark(d, R["mode"], 1, RED, badge_xy=(1444, 24), r=14)
        mark(d, (1284, 88, 1446, 142), 2, RED, badge_xy=(1450, 86), r=14)
        mark(d, (52, 146, 1230, 550), 3, RED, badge_xy=(46, 144), r=14)
        mark(d, (52, 84, 1230, 130), 4, BLUE, badge_xy=(46, 82), r=14)
    body = exec_body(draw, W, H)
    return build(os.path.join(OUT, "fig15-tistory.png"),
                 "티스토리 — 기본모드에서 HTML 모드로 바꾸는 자리 (로그인 필요)", "4장 · 그림 15 · 관리자 화면 도해", body,
                 [(1, RED, "글쓰기 오른쪽 위 ‘기본모드’를 누르면 모드 목록이 열립니다. 여기서 HTML을 고릅니다."),
                  (2, RED, "HTML 모드: 소제목(h2·h3) 계층, 표, 이미지 alt를 직접 넣습니다. 검색로봇(Yeti·Googlebot)이 읽는 뼈대입니다."),
                  (3, RED, "본문 코드: 제목은 h1이 아니라 글 제목이 이미 h1이므로 h2부터 시작합니다. 표는 table로, 이미지는 alt로."),
                  (4, BLUE, "제목 칸: 네이버 블로그와 같은 공식(그림 5)을 그대로 씁니다. 같은 글이라도 문장을 새로 써야 유사문서로 묶이지 않습니다.")],
                 FOOT + " · 로그인 후 화면 도해.")


# ---------------------------------------------------------------- F16 Search Console 실제
def f16():
    im = load(B + "f17-searchconsole-2026-12-18-003559.png", width=1500)
    d = ImageDraw.Draw(im)
    s = 1500 / 1920.0
    def S(b): return tuple(int(v * s) for v in b)
    mark(d, S((430, 220, 960, 280)), 1, BLUE)
    mark(d, S((430, 300, 960, 400)), 2, BLUE)
    mark(d, S((120, 30, 340, 70)), 3, RED)
    mark(d, S((430, 560, 960, 660)), 4, BLUE)
    return build(os.path.join(OUT, "fig16-searchconsole.png"),
                 "Google Search Console — 구글 쪽 문을 여는 곳", "4장 · 그림 16", im,
                 [(1, BLUE, "검색 애널리틱스: 어떤 검색어로 노출·클릭됐는지 봅니다. 구글 유입 비중(8월 27%)을 확인하는 창입니다."),
                  (2, BLUE, "색인 생성 범위·사이트맵: 구글이 우리 글을 몇 개나 색인했는지 확인합니다."),
                  (3, RED, "‘시작하기’ → 속성 추가(URL 접두어) → baekma.tistory.com → 소유 확인 → Sitemaps에 sitemap.xml 제출."),
                  (4, BLUE, "URL 검사: 새 글 주소를 넣어 색인을 요청하고, 어떤 크롤링·색인 정보가 잡혔는지 봅니다.")],
                 FOOT, source="출처: search.google.com/search-console/about 실제 화면 캡처 (2026-12-18)")


# ---------------------------------------------------------------- F17 데이터랩 복합
def f17():
    top = load(B + "f10-datalab-bottom-2026-12-18-003402.png", crop=(380, 300, 1500, 740), width=1500)
    bot = load(B + "f08-datalab-2026-12-18-003348.png", crop=(400, 90, 1490, 760), width=1500)
    W = 1500
    gap = 40
    H = top.size[1] + gap + bot.size[1]
    im = Image.new("RGB", (W, H), (255, 255, 255))
    im.paste(top, (0, 0))
    im.paste(bot, (0, top.size[1] + gap))
    set_img(im)
    d = ImageDraw.Draw(im)
    d.text((16, top.size[1] + 8), "↑ 조회 기준 (같은 화면, 스크롤을 이어 붙임)   ↓ 조회 결과 그래프", font=F(15, "sb"), fill=MUTED)
    mark(d, (520, 0, 720, 46), 1, RED, badge_xy=(516, 2))
    mark(d, (724, 0, 1420, 46), 2, RED, badge_xy=(1424, 2))
    mark(d, (505, 325, 720, 370), 3, RED, badge_xy=(500, 323))
    mark(d, (820, 640, 1050, 690), 4, RED, badge_xy=(816, 636))
    y0 = top.size[1] + gap
    mark(d, (170, y0 + 155, 1390, y0 + 690), 5, BLUE)
    mark(d, (1240, y0 + 780, 1400, y0 + 815), 6, BLUE)
    return build(os.path.join(OUT, "fig17-datalab.png"),
                 "네이버 데이터랩 — 검색어트렌드로 시즌을 달력에 올리기 (로그인 불필요)", "4장 · 그림 17", im,
                 [(1, RED, "주제어1: 학교명을 넣습니다. 하위 주제어(2)에 ‘백석고수학, 백석고내신, 백석고기말고사’처럼 비교할 말을 쉼표로 넣습니다."),
                  (2, RED, "하위 주제어는 한 주제어에 최대 20개까지. 최대 5개 주제를 한 그래프에 겹쳐 볼 수 있습니다."),
                  (3, RED, "기간: 1년/3년/5년 또는 직접 입력. 범위(모바일·PC), 성별, 연령을 좁혀 우리 학부모에 가깝게 볼 수 있습니다."),
                  (4, RED, "‘네이버 검색 데이터 조회’ 버튼을 눌러야 그래프가 그려집니다. 조회는 무료이고 로그인도 필요 없습니다."),
                  (5, BLUE, "결과 그래프: 0~100의 상대 지수입니다. 절대 검색량이 아니라 ‘그 기간 중 가장 높았던 때를 100’으로 둔 값입니다."),
                  (6, BLUE, "‘다운로드’로 CSV를 받아 엑셀 콘텐츠 캘린더에 붙입니다. 봉우리 2~4주 전에 글을 예약 발행합니다.")],
                 FOOT, source="출처: datalab.naver.com 검색어트렌드에 ‘백석고 + 하위 주제어 4개’를 넣어 조회한 화면 캡처 (2026-12-18)")


# ---------------------------------------------------------------- F18 크리에이터 어드바이저
def f18():
    left = load(B + "f15-ca-notice-2026-12-18-003518.png", crop=(600, 500, 1300, 945), width=900)
    right = load(B + "f14-creator-advisor-2026-12-18-003507.png", crop=(600, 130, 1300, 560), width=560)
    W = 1500
    H = max(left.size[1], right.size[1]) + 10
    im = Image.new("RGB", (W, H), (247, 248, 250))
    im.paste(left, (0, 0))
    im.paste(right, (620, 40))
    set_img(im)
    d = ImageDraw.Draw(im)
    d.text((620, 12), "진입 화면 (creator-advisor.naver.com)", font=F(15, "sb"), fill=MUTED)
    d.text((0, H - 26), "공식 서비스 소개 화면의 앱 목업 — 상단 탭이 실제 메뉴 구조", font=F(14, "r"), fill=MUTED)
    mark(d, (600, 620, 830, 660), 1, RED)
    mark(d, (620, 468, 1180, 500), 2, RED)
    mark(d, (620, 40, 1180, 510), 3, BLUE, badge_xy=(1186, 38))
    return build(os.path.join(OUT, "fig18-creator-advisor.png"),
                 "크리에이터 어드바이저 — 유입분석 > 검색 유입어로 들어가는 첫 화면 (로그인 필요)", "5장 · 그림 18", im,
                 [(1, RED, "공식 서비스 소개에 실린 앱 화면: 상단 탭이 홈 / 통합 데이터 / 유입분석 / 리워드 / 트렌드 / 더보기로 되어 있습니다. ‘유입분석’이 우리가 매달 보는 곳입니다."),
                  (2, RED, "채널 선택: 블로그(myunginbm)를 고릅니다. 계정이 여러 개면 여기서 바꿉니다."),
                  (3, BLUE, "진입: creator-advisor.naver.com → [로그인하고 서비스 이용하기] → 네이버 로그인 → 채널 선택 → 유입분석 → 검색어(월별). 로그인 없이는 열리지 않습니다.")],
                 FOOT, source="출처: creator-advisor.naver.com 진입 화면 + 크리에이터 어드바이저 공식 ‘서비스 소개’ 화면 캡처 (2026-12-18)")


# ---------------------------------------------------------------- F19 검색광고 + 키워드 도구
def f19():
    top = load(B + "f11-ads-naver-2026-12-18-003432.png", crop=(900, 0, 1920, 80), width=1500)
    W = 1500
    th = top.size[1]
    mock_h = 470
    im = Image.new("RGB", (W, th + 20 + mock_h), (247, 248, 250))
    im.paste(top, ((W - top.size[0]) // 2, 0))
    set_img(im)
    d = ImageDraw.Draw(im)
    y0 = th + 20
    rr(d, (20, y0, 1480, y0 + mock_h - 10), r=12, fill=(255, 255, 255), outline=(205, 212, 222), width=2)
    d.rectangle([20, y0, 1480, y0 + 44], fill=(245, 246, 248))
    d.text((40, y0 + 12), "로그인 후 화면 — 검색광고 > 도구 > 키워드 도구", font=F(16, "xb"), fill=INK)
    d.text((1240, y0 + 14), "로그인 필요", font=F(14, "sb"), fill=RED)
    # left nav
    for i, (m, on) in enumerate([("홈", False), ("검색광고", True), ("도구", True), ("리포트", False), ("결제", False)]):
        y = y0 + 66 + i * 34
        if on:
            rr(d, (38, y - 6, 190, y + 24), r=6, fill=(232, 245, 241))
        d.text((54, y), m, font=F(15, "sb" if on else "r"), fill=TEAL if on else INK2)
    rr(d, (204, y0 + 90, 470, y0 + 126), r=6, fill=(255, 249, 235), outline=(226, 190, 120))
    d.text((216, y0 + 98), "도구 ▾ → 키워드 도구", font=F(14, "sb"), fill=(120, 88, 20))
    # query panel
    d.text((520, y0 + 62), "연관키워드 조회 기준", font=F(16, "xb"), fill=INK)
    rr(d, (520, y0 + 92, 1200, y0 + 136), r=6, fill=(250, 251, 252), outline=(214, 220, 228))
    d.text((534, y0 + 102), "백석고, 백석고수학, 백석고내신, 일산학원, 백마학원  (최대 5개)", font=F(14, "r"), fill=INK)
    rr(d, (1212, y0 + 92, 1330, y0 + 136), r=6, fill=(3, 178, 108))
    d.text((1271, y0 + 114), "조회", font=F(15, "xb"), fill=(255, 255, 255), anchor="mm")
    # result table
    cols = ["연관키워드", "월간검색수 PC", "월간검색수 모바일", "경쟁정도"]
    xs = [520, 800, 960, 1130]
    for i, c in enumerate(cols):
        d.text((xs[i], y0 + 160), c, font=F(13, "sb"), fill=INK2)
    d.line([(520, y0 + 182), (1460, y0 + 182)], fill=LINE)
    rows = [("백석고", "1,900", "12,400", "높음"), ("백석고 수학", "320", "2,100", "중간"),
            ("백석고 내신", "< 10", "190", "낮음"), ("일산 수학학원", "2,400", "18,900", "높음")]
    for i, r in enumerate(rows):
        y = y0 + 194 + i * 34
        d.text((520, y), r[0], font=F(14, "sb"), fill=INK)
        for j in range(1, 4):
            d.text((xs[j], y), r[j], font=F(14, "r"), fill=INK2)
    rr(d, (1360, y0 + 340, 1460, y0 + 376), r=6, fill=(232, 245, 241), outline=(0, 150, 136))
    d.text((1410, y0 + 358), "다운로드", font=F(13, "sb"), fill=(0, 110, 100), anchor="mm")
    rr(d, (520, y0 + 344, 1330, y0 + 440), r=8, fill=(240, 248, 246), outline=(0, 150, 136))
    d.text((534, y0 + 354), "광고를 집행하지 않아도 검색량은 무료로 볼 수 있습니다(가입만 필요).", font=F(14, "sb"), fill=(0, 100, 92))
    d.text((534, y0 + 380), "‘< 10’은 0이 아니라 ‘한 달에 10회 미만’이라는 뜻입니다.", font=F(14, "r"), fill=(0, 100, 92))
    d.text((534, y0 + 406), "경쟁정도는 ‘광고 경쟁’이지 플레이스·블로그 순위와는 별개입니다.", font=F(14, "r"), fill=(0, 100, 92))
    mark(d, (1462, 18, 1540, 62), 1, RED, badge_xy=(1466, 16), r=14) if False else None
    mark(d, (36, y0 + 56, 200, y0 + 300), 2, RED, badge_xy=(30, y0 + 54), r=14)
    mark(d, (516, y0 + 88, 1334, y0 + 140), 3, RED, badge_xy=(1336, y0 + 86), r=14)
    mark(d, (516, y0 + 152, 1356, y0 + 330), 4, BLUE, badge_xy=(510, y0 + 150), r=14)
    return build(os.path.join(OUT, "fig19-keyword-tool.png"),
                 "네이버 검색광고 — 키워드 도구로 월간 검색량 확인 (로그인 필요)", "5장 · 그림 19", im,
                 [(1, RED, "searchad.naver.com은 ads.naver.com(네이버애즈)으로 넘어갑니다. 오른쪽 위 [로그인]으로 네이버 아이디 로그인."),
                  (2, RED, "로그인하면 왼쪽에 메뉴가 생깁니다. 검색광고 > 도구 > 키워드 도구. 광고 캠페인을 만들 필요는 없습니다."),
                  (3, RED, "조회 기준: 키워드를 최대 5개까지 줄바꿈·쉼표로 넣고 [조회]. 웹사이트·업종·시즌월을 함께 지정할 수 있습니다."),
                  (4, BLUE, "결과 표: 월간검색수(PC/모바일)·경쟁정도·월평균노출광고수. [다운로드]로 엑셀을 받아 제목 후보표에 붙입니다."),
                  (None, MUTED, "공식 경로: [네이버애즈 > 검색광고 > 도구 > 키워드 도구] — 네이버애즈 도움말(2026-11-04 최종 수정)에 적힌 그대로입니다.")],
                 FOOT, source="출처: ads.naver.com 실제 화면 캡처(상단) + 로그인 후 화면 도해(아래). 도해의 수치는 예시입니다.")


# ---------------------------------------------------------------- F20 UTM 도해
def f20():
    W, H = 1500, 520
    def draw(d, w, h):
        d.text((48, 24), "UTM 꼬리표 — 링크 끝에 ‘어디서 눌렀는지’를 적어 두는 표시", font=F(24, "xb"), fill=INK)
        parts = [("https://bm.myunginedu.co.kr/", (28, 30, 38)),
                 ("?", (120, 128, 140)),
                 ("utm_source=blog", (219, 68, 55)),
                 ("&", (120, 128, 140)),
                 ("utm_medium=post", (32, 104, 196)),
                 ("&", (120, 128, 140)),
                 ("utm_campaign=2026winter", (0, 122, 112))]
        rr(d, (48, 70, 1452, 132), r=10, fill=(250, 251, 252), outline=(214, 220, 228), width=2)
        x = 66
        for t, c in parts:
            f = F(21, "sb")
            d.text((x, 88), t, font=f, fill=c)
            x += d.textlength(t, font=f)
        # table
        rows = [("utm_source", "어디서 (블로그·플레이스·문자·인스타)", "blog, place, sms, insta"),
                ("utm_medium", "어떤 방식 (글·소식·프로필)", "post, notice, profile"),
                ("utm_campaign", "어느 캠페인 (시기·목적)", "2026winter, gradecut, exam1211")]
        d.text((48, 152), "쓰는 값은 세 개면 충분합니다", font=F(18, "xb"), fill=INK)
        for i, (k, a, b) in enumerate(rows):
            y = 186 + i * 52
            rr(d, (48, y, 1452, y + 44), r=8, fill=(255, 255, 255), outline=(226, 230, 236), width=1)
            d.text((64, y + 12), k, font=F(16, "sb"), fill=TEAL)
            d.text((300, y + 12), a, font=F(15, "r"), fill=INK2)
            d.text((900, y + 12), b, font=F(15, "sb"), fill=INK)
        # where to paste
        rr(d, (48, 350, 730, 480), r=10, fill=(240, 248, 246), outline=(0, 150, 136), width=2)
        d.text((66, 360), "어디에 붙이나", font=F(16, "xb"), fill=(0, 100, 92))
        d.text((66, 390), "· 스마트플레이스 ‘홈페이지’ 주소", font=F(14, "r"), fill=(0, 90, 82))
        d.text((66, 414), "· 리틀리 링크 카드", font=F(14, "r"), fill=(0, 90, 82))
        d.text((66, 438), "· 블로그 본문의 ‘상담·위치 보기’ 링크", font=F(14, "r"), fill=(0, 90, 82))
        rr(d, (760, 350, 1452, 480), r=10, fill=(255, 249, 235), outline=(226, 190, 120), width=2)
        d.text((778, 360), "어디서 보나", font=F(16, "xb"), fill=(120, 88, 20))
        d.text((778, 390), "· 홈페이지 통계(구글 애널리틱스 등)의 ‘소스/매체’", font=F(14, "r"), fill=(120, 88, 20))
        d.text((778, 414), "· 없으면 → 상담 기록표에 ‘블로그’로 적힌 건수와 비교", font=F(14, "r"), fill=(120, 88, 20))
        d.text((778, 438), "· UTM은 ‘누가 눌렀나’가 아니라 ‘어디서 눌렀나’만 알려줍니다", font=F(14, "r"), fill=(120, 88, 20))
    body = exec_body(draw, W, H)
    return build(os.path.join(OUT, "fig20-utm.png"),
                 "링크 꼬리표(UTM) — 문제 8의 ‘마지막 두 칸’을 세는 도구", "5장 · 그림 20 · 도해", body,
                 [(None, RED, "규칙: 소문자만, 띄어쓰기 대신 밑줄, 같은 채널은 늘 같은 값. 값이 흔들리면 통계가 갈라집니다."),
                  (None, TEAL, "홈페이지가 리틀리(litt.ly)라면 UTM이 그대로 전달되지 않을 수 있습니다. 이때는 리틀리 자체 통계(클릭 수)를 함께 기록합니다."),
                  (None, MUTED, "상담 기록표의 ‘어디서 알게 되셨나요’ 한 줄이 UTM보다 정확합니다. 둘을 나란히 두고 비교하세요.")],
                 FOOT)


# ---------------------------------------------------------------- F21 리틀리 실제
def f21():
    im = load(B + "f18-littly-2026-12-18-003611.png", width=1500)
    d = ImageDraw.Draw(im)
    s = 1500 / 1920.0
    def S(b): return tuple(int(v * s) for v in b)
    mark(d, S((600, 205, 1320, 250)), 1, RED, label="2026 여름 시간표 — 12월인데 여름")
    mark(d, S((600, 268, 1320, 312)), 2, BLUE, label="HOME 링크 (UTM 붙일 자리)")
    mark(d, S((600, 322, 1320, 366)), 3, BLUE, label="BLOG 링크")
    mark(d, S((600, 640, 1320, 740)), 4, BLUE, label="주소·지도")
    return build(os.path.join(OUT, "fig21-littly.png"),
                 "리틀리 — 플레이스·블로그가 모이는 프로필 링크 (지금 첫 버튼이 여름 시간표)", "5장 · 그림 21", im,
                 [(1, RED, "지금 첫 버튼이 ‘2026 여름 시간표’입니다. 12월에 학부모가 처음 눌러 보는 자리가 여름 자료면 신뢰가 꺾입니다. 겨울/2027 시간표로 바꾸는 것이 첫 조치입니다."),
                  (2, BLUE, "HOME·BLOG 링크: 여기에 UTM 꼬리표(그림 20)를 붙이면 채널별 클릭을 셀 수 있습니다."),
                  (3, BLUE, "BLOG 링크가 곧 블로그 유입 통로입니다. 리틀리 통계(클릭 수)와 블로그 유입을 함께 봅니다."),
                  (4, BLUE, "주소·지도·전화가 한 화면에 있습니다. 플레이스의 ‘홈페이지’가 이 주소를 가리키고 있습니다.")],
                 FOOT, source="출처: litt.ly/myungin_baekma 실제 화면 캡처 (2026-12-18)")


# ---------------------------------------------------------------- F22 카카오 채널
def f22():
    top = load(B + "f19-kakao-2026-12-18-003627.png", crop=(0, 0, 1920, 90), width=1500)
    W, H = 1500, 470
    im = Image.new("RGB", (W, H), (247, 248, 250))
    im.paste(top, (0, 0))
    set_img(im)
    d = ImageDraw.Draw(im)
    # phone mock
    rr(d, (60, 110, 470, 450), r=24, fill=(255, 255, 255), outline=(160, 168, 180), width=3)
    d.rectangle([60, 110, 470, 160], fill=(254, 229, 0))
    d.text((80, 124), "대치명인학원 백마캠퍼스", font=F(15, "xb"), fill=(60, 50, 0))
    d.text((86, 180), "안녕하세요! 상담을 도와드릴게요.", font=F(14, "r"), fill=INK)
    d.text((86, 210), "처음 저희를 어떻게 알게 되셨나요?", font=F(14, "sb"), fill=INK)
    for i, t in enumerate(["블로그 글", "네이버 플레이스", "인스타·밴드", "지인 소개"]):
        y = 244 + i * 44
        rr(d, (86, y, 300, y + 34), r=17, fill=(240, 244, 250), outline=(200, 210, 225))
        d.text((108, y + 9), t, font=F(14, "sb"), fill=(40, 70, 130))
    d.text((86, 424), "버튼 4개 = 상담 경로 4칸", font=F(12, "r"), fill=MUTED)
    # right: menu path
    d.text((520, 120), "카카오톡 채널 — 채팅 시작 시 한 번 묻기", font=F(20, "xb"), fill=INK)
    box = [("1", "business.kakao.com", "카카오비즈니스 → 오른쪽 위 [로그인]"),
           ("2", "채널", "상단 메뉴 채널 → 채널 관리자센터(내 채널)"),
           ("3", "비즈도구 > 챗봇", "챗봇 시나리오에서 ‘웰컴봇’ 블록 추가"),
           ("4", "버튼 4개", "블로그 / 플레이스 / 인스타 / 지인 소개"),
           ("5", "채팅 > 통계", "버튼별 선택 수를 매월 기록")]
    for i, (n, a, b) in enumerate(box):
        y = 170 + i * 56
        badge(d, (540, y + 12), n, TEAL, r=14, size=16)
        d.text((570, y), a, font=F(16, "sb"), fill=TEAL)
        d.text((790, y + 2), b, font=F(14, "r"), fill=INK2)
    d.text((520, 452), "이 5단계가 ‘해결 8’의 카카오 채널 항목입니다. 로그인 없이는 3번부터 볼 수 없습니다.", font=F(14, "r"), fill=MUTED)
    mark(d, (40, 96, 490, 458), 1, RED, badge_xy=(36, 94), r=14)
    mark(d, (500, 110, 1470, 462), 2, BLUE, badge_xy=(1474, 108), r=14)
    return build(os.path.join(OUT, "fig22-kakao.png"),
                 "카카오톡 채널 — 상담 경로를 버튼 4개로 받는 자리", "5장 · 그림 22", im,
                 [(1, RED, "채팅이 시작될 때 ‘어디서 보고 오셨나요?’ 버튼 4개를 띄웁니다. 학부모는 한 번 누르고, 우리는 채널별 상담 수를 셉니다."),
                  (2, BLUE, "경로: business.kakao.com(옛 center-pf.kakao.com → 자동 이동) → 로그인 → 채널 → 채널 관리자센터 → 비즈도구 > 챗봇 → 웰컴봇에 버튼 추가 → 채팅 > 통계. 로그인이 필요합니다."),
                  (None, MUTED, "상단 띠는 business.kakao.com 실제 화면 캡처(2026-12-18), 아래는 로그인 후 화면 도해입니다.")],
                 FOOT)


for fn in [f11, f12, f13, f14, f15, f16, f17, f18, f19, f20, f21, f22]:
    print(fn())
