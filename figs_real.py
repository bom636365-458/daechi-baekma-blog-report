# -*- coding: utf-8 -*-
"""실제 관리자 PC 캡처(2026-12-18) 8장을 주석 도판으로 다시 만든다.
그림 8·9·10·12·13·14·16·18을 attachments/2026-12-18/ 캡처에서 새로 뽑는다.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw, ImageFilter
from figlib import *

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "images")
SRC = "/workspace/attachments/2026-12-18/"
FOOT = "대치명인학원 백마캠퍼스 · 네이버 SEO·AEO·GEO 실전 지침서"

C01 = SRC + "01_blog_admin_main-08f62a28f53044baa1c228730d3cdf57.jpg"
C02 = SRC + "02_blog_menu_post_video_management-6f09f4c5fa2e40f7bfabd97d80d7d907.jpg"
C03 = SRC + "03_blog_category_management-040e714b0e174d39afa654f3bdfba05c.jpg"
C04 = SRC + "04_blog_post_move_dialog-302b4af5c8504df48fb44b25cdd88ca0.jpg"
C05 = SRC + "05_blog_newpost_publish_settings-ee909ae3aacd4eef8d25ed863658fb68.jpg"
C06 = SRC + "06_smartplace_basic_info-896aeb4346db4eb4a57a12e294c859c8.jpg"
C17 = SRC + "17_smartplace_additional_info-bcbd008adf96460ca415bab06dde319c.jpg"
C14 = SRC + "14_blog_basic_info-19e1a738a9e7412c8a0424a5f2da52ac.jpg"
C07 = SRC + "07_searchadvisor_site_list-3bcf5796894d4b0099e42d30be95cdf6.jpg"
C08 = SRC + "08_searchadvisor_summary-bf30b4e71adb4a24bc52531a41be4f69.jpg"
C09 = SRC + "09_searchadvisor_request_menu-1047564382164924b936cf47277fb8e8.jpg"
C10 = SRC + "10_searchadvisor_validation_menu-b24b43c5dd8742f09e5b040a6f5e43d1.jpg"
C11 = SRC + "11_creator_advisor_searchterms-4badab5467624845a82f8db526c95a6c.jpg"
C16 = SRC + "16_creator_advisor_inflow_path-5a07874f3dc34aa0ae16a0667195427e.jpg"
C12 = SRC + "12_searchconsole_no_property-97de970e94a045009f3d711346746311.jpg"


def crop_scaled(path, crop, width, blur=None):
    im = Image.open(path).convert("RGB")
    if crop:
        im = im.crop(crop)
    if blur:
        im = im.filter(ImageFilter.GaussianBlur(blur))
    w, h = im.size
    return im.resize((width, round(h * width / w)), Image.LANCZOS)


def label_strip(d, xy, txt, size=18, color=TEAL, w=None):
    x, y = xy
    f = F(size, "xb")
    tw = d.textlength(txt, font=f)
    rr(d, (x, y, x + (w or int(tw) + 28), y + 32), r=8, fill=(232, 244, 241), outline=(160, 205, 198), width=1)
    d.text((x + 14, y + 15), txt, font=f, fill=color, anchor="lm")


# ================================================================ 그림 8 (2장)
def f08():
    im = crop_scaled(C05, None, 1500)   # 1500 x 937
    set_img(im)
    d = ImageDraw.Draw(im)
    s = 1500 / 1920.0

    def S(b):
        return tuple(int(v * s) for v in b)

    # toolbar (아이콘 + 라벨 전체 높이 50~98)
    mark(d, S((20, 50, 62, 98)), 1, BLUE, badge_xy=S((52, 38)))
    mark(d, S((212, 50, 260, 98)), 2, BLUE, badge_xy=S((212, 38)))
    mark(d, S((514, 50, 554, 98)), 3, RED, badge_xy=S((514, 38)))
    mark(d, S((626, 50, 666, 98)), 4, BLUE, badge_xy=S((626, 38)))
    # right panel
    mark(d, S((1468, 54, 1880, 104)), 5, BLUE, badge_xy=S((1456, 54)))
    mark(d, S((1468, 152, 1880, 236)), 6, BLUE, badge_xy=S((1456, 152)))
    mark(d, S((1480, 212, 1882, 318)), 7, RED, badge_xy=S((1468, 232)))
    mark(d, S((1468, 368, 1880, 452)), 8, BLUE, badge_xy=S((1456, 368)))
    mark(d, S((1468, 486, 1840, 612)), 9, RED, badge_xy=S((1456, 486)))
    mark(d, S((1752, 622, 1884, 686)), 10, RED, badge_xy=S((1740, 612)))
    return build(os.path.join(OUT, "fig08-editor.png"),
                 "스마트에디터 ONE — 실제 발행 설정 패널과 본문 도구 막대",
                 "2장 · 그림 8 · 실제 캡처", im,
                 [(1, BLUE, "사진 — 사진을 본문에 넣은 뒤, 사진을 한 번 더 클릭하면 대체텍스트 입력칸이 열립니다(이 캡처는 빈 새 글이라 사진이 아직 없어 입력칸이 보이지 않습니다)."),
                  (2, BLUE, "인용구 — 질문형 소제목을 인용구 서식으로 씁니다. AI 브리핑이 질문→답 쌍을 잘라 가기 좋습니다."),
                  (3, RED, "표 — 문항 구성·등급컷·시간표를 ‘이미지’가 아니라 글자 표로 넣습니다. D.I.A.+의 문서 구조 평가가 여기에 닿습니다."),
                  (4, BLUE, "장소 — ‘대치명인학원 백마캠퍼스’를 검색해 지도 카드를 붙입니다. 전화번호는 본문에 글자로도 적습니다."),
                  (5, BLUE, "카테고리 — 발행 전에 새 5개 구조(학교별·학년별·강사 브랜드관·입시·설명회·학원 안내) 중 맞는 폴더를 고릅니다. 지금은 ‘백마명인학원’이 잡혀 있습니다."),
                  (6, BLUE, "공개 설정 — 기본값은 전체공개. 이웃공개·서로이웃공개·비공개는 검색 노출에서 빠지므로 정보글은 전체공개로 둡니다."),
                  (7, RED, "발행 설정 — 검색허용이 켜져 있어야 검색에 노출됩니다. 댓글·공감 허용, 블로그/카페 공유 링크 허용도 그대로 두고, 늘 같은 값이면 [이 설정을 기본값으로 유지]를 체크합니다."),
                  (8, BLUE, "태그 편집 — 태그는 최대 30개까지. 10개 내외로, 본문에 실제로 다룬 학교·과목·시험 이름만 넣습니다."),
                  (9, RED, "발행 시간 — [예약]을 고르면 날짜·시간 칸이 열립니다. 캡처는 2026. 12. 18. 15:30으로 잡혀 있고 ‘설정한 시간으로 예약 발행됩니다’ 안내가 붙습니다."),
                  (10, RED, "발행 — 누르면 설정한 시각으로 예약 발행이 확정됩니다.")],
                 FOOT + " · 실제 관리자 화면",
                 source="출처: blog.naver.com/myunginbm 관리자 PC — 새 글쓰기 화면의 발행 설정 패널 (2026-12-18 캡처)")


# ================================================================ 그림 9 (3장)
def f09():
    W = 1500
    PW = 660
    GAP = 24
    LX = (W - (PW * 2 + GAP)) // 2
    RX = LX + PW + GAP
    cropA = (0, 55, 960, 865)
    cropB = (210, 115, 950, 730)
    cropC = (210, 232, 985, 835)
    cropD = (0, 10, 460, 320)
    images = {
        "A": crop_scaled(C14, cropA, PW),
        "B": crop_scaled(C02, cropB, PW),
        "C": crop_scaled(C03, cropC, PW),
        "D": crop_scaled(C04, cropD, PW),
    }
    for k, v in images.items():
        print("panel", k, v.size)
    LAB = 34
    row1_h = LAB + max(images["A"].size[1], images["C"].size[1])
    row2_h = LAB + max(images["B"].size[1], images["D"].size[1])
    H = row1_h + 20 + row2_h
    im = Image.new("RGB", (W, H), (244, 246, 249))
    d = ImageDraw.Draw(im)
    set_img(im)

    def place(key, x, y0, row_h, label):
        img = images[key]
        label_strip(d, (x, y0), label, 17)
        yy = y0 + LAB + (row_h - LAB - img.size[1]) // 2
        im.paste(img, (x, yy))
        d.rectangle([x, yy, x + img.size[0] - 1, yy + img.size[1] - 1], outline=(206, 212, 222), width=1)
        return x, yy

    ax, ay = place("A", LX, 0, row1_h, "A · 기본 설정 › 기본 정보 관리 — 블로그 정보")
    cx, cy = place("C", RX, 0, row1_h, "C · 메뉴·글·동영상 관리 › 블로그 — 카테고리 관리·설정")
    bx, by = place("B", LX, row1_h + 20, row2_h, "B · 메뉴·글·동영상 관리 › 상단메뉴 설정")
    dx, dy = place("D", RX, row1_h + 20, row2_h, "D · 글 관리 › 글 이동 팝업")

    def M(crop, origin):
        ox, oy = crop[0], crop[1]
        px, py = origin
        sc = PW / (crop[2] - crop[0])
        def f(b):
            if len(b) == 2:
                b = (b[0], b[1], b[0], b[1])
            return (px + int((b[0] - ox) * sc), py + int((b[1] - oy) * sc),
                    px + int((b[2] - ox) * sc), py + int((b[3] - oy) * sc))
        return f

    A = M(cropA, (ax, ay))
    B = M(cropB, (bx, by))
    C = M(cropC, (cx, cy))
    D = M(cropD, (dx, dy))

    # A — 기본정보
    mark(d, A((360, 380, 600, 425)), 1, BLUE)
    mark(d, A((360, 468, 680, 520)), 2, RED)
    mark(d, A((360, 560, 680, 605)), 2, RED)
    mark(d, A((360, 630, 680, 792)), 3, BLUE)
    mark(d, A((360, 786, 680, 845)), 3, BLUE)
    # B — 상단메뉴
    mark(d, B((672, 580, 925, 690)), 4, RED, badge_xy=B((905, 590))[0:2])
    mark(d, B((378, 590, 590, 626)), 5, BLUE, badge_xy=B((604, 608))[0:2])
    # C — 카테고리 관리
    mark(d, C((240, 298, 502, 330)), 6, RED, badge_xy=C((478, 314))[0:2])
    mark(d, C((238, 268, 332, 295)), 7, BLUE, badge_xy=C((238, 286))[0:2])
    mark(d, C((562, 772, 628, 824)), 8, RED)
    # D — 글 이동
    mark(d, D((50, 124, 425, 160)), 9, RED)
    mark(d, D((40, 190, 460, 245)), 10, BLUE)
    mark(d, D((370, 264, 442, 308)), 11, RED)

    return build(os.path.join(OUT, "fig09-manage.png"),
                 "블로그 관리 실제 화면 — 기본정보·상단메뉴·카테고리·글 이동",
                 "3장 · 그림 9 · 실제 캡처", im,
                 [(1, BLUE, "블로그 주소 https://blog.naver.com/myunginbm — 2023.05.31 변경. 주소는 그대로 두고 이름·소개를 손봅니다."),
                  (2, RED, "블로그명 ‘대치명인학원 백마캠퍼스’ · 별명 ‘백마명인학원’ — 검색 결과·프로필·댓글에 보이는 이름입니다."),
                  (3, BLUE, "소개글 “[입시의 명문] 대치명인학원 백마캠퍼스! 국어,영어,수학,탐구,한국사,논술, 입시성공을 위한 전문강사진의 성적향상 로드맵!”(홍보 문구) · 내 블로그 주제 ‘교육·학문’ — 프로필 영역에 노출됩니다."),
                  (4, RED, "상단메뉴 ‘선택한 메뉴’ — 김정연국어·영어·수학·설명회. 최대 5개 중 4개가 강사 브랜드 메뉴로 채워져 있습니다."),
                  (5, BLUE, "왼쪽 ‘블로그 카테고리’ 맨 위 ‘카테고리 전체보기 (2129)’ — 전체 글이 2,129개 폴더 항목으로 잡혀 있습니다."),
                  (6, RED, "카테고리 관리·설정 — 맨 위 ‘카테고리 전체보기 (2129)’. 설명회(213: 설명회 안내 86·설명회 이야기 96·특강/공개강의 56), 입시정보(144: 2028 대입 7·2027 대입 23·2026 대입 80·대입 컨설팅 10…)처럼 기존 폴더가 그대로 있습니다."),
                  (7, BLUE, "[+카테고리 추가] — 새 5개 구조의 상위 폴더를 먼저 만들고 [+구분선 추가]로 구역을 나눕니다."),
                  (8, RED, "[확인] — 오른쪽에서 공개설정(공개/비공개)·글보기(블로그형/앨범형)·목록보기(목록열기 15줄 보기)·정렬을 고른 뒤 누르면 저장됩니다."),
                  (9, RED, "글 이동 — [블로그 ▾][백마명인학원 ▾]에서 옮길 대상 카테고리를 고르고 [확인](⑪). 글 관리에서 체크한 글이 한 번에 옮겨집니다."),
                  (10, BLUE, "안내문 ‘글로내기한 글은 비공개 카테고리로 이동되지 않습니다.’ — 대상 폴더의 공개설정이 ‘공개’인지 먼저 봅니다."),
                  (11, RED, "[확인] — 누르면 이동 실행. 주 1회, 한 번에 20~30편씩만 옮깁니다.")],
                 FOOT + " · 실제 관리자 화면",
                 source="출처: blog.naver.com/myunginbm 관리자 PC — 기본 설정·상단메뉴 설정·카테고리 관리·설정·글 이동 (2026-12-18 캡처)")


# ================================================================ 그림 10 (3장)
def f10():
    W = 1500
    crop = (1340, 30, 1912, 700)
    cap = crop_scaled(C05, crop, 760)   # 760 x 890
    CY = 48
    H = cap.size[1] + CY + 6
    im = Image.new("RGB", (W, H), (244, 246, 249))
    d = ImageDraw.Draw(im)
    set_img(im)
    CX = 700
    label_strip(d, (CX, 6), "실제 발행 설정 패널 — [예약] 선택 상태", 18)
    im.paste(cap, (CX, CY))
    d.rectangle([CX, CY, CX + cap.size[0] - 1, CY + cap.size[1] - 1], outline=(206, 212, 222), width=1)

    # 왼쪽 안내 카드
    rr(d, (24, 6, 664, H - 8), r=16, fill=(255, 255, 255), outline=(206, 212, 222), width=2)
    d.rectangle([24, 6, 664, 72], fill=(0, 122, 112))
    d.text((48, 39), "예약 발행이 만드는 주 5편 리듬", font=F(24, "xb"), fill=(255, 255, 255), anchor="lm")
    rows = [("월", "시간표 · 설명회 안내", "주 시작에 학부모가 일정을 확인"),
            ("화~목", "시험분석 · 정보글", "가장 무거운 콘텐츠를 주 중반에"),
            ("금", "강사 브랜드관", "주말 상담 전에 강사 정보가 보이도록")]
    y = 96
    for day, what, why in rows:
        rr(d, (48, y, 640, y + 150), r=12, fill=(248, 250, 251), outline=(214, 220, 228), width=2)
        rr(d, (62, y + 20, 170, y + 130), r=10, fill=(232, 244, 241), outline=(160, 205, 198), width=1)
        d.text((116, y + 75), day, font=F(28, "xb"), fill=TEAL, anchor="mm")
        d.text((192, y + 46), what, font=F(23, "xb"), fill=INK, anchor="lm")
        d.text((192, y + 94), why, font=F(17, "r"), fill=INK2, anchor="lm")
        y += 168
    rr(d, (48, y + 4, 640, y + 168), r=12, fill=(255, 249, 235), outline=(226, 190, 120), width=2)
    d.text((66, y + 24), "한 번에 몰아 써도 됩니다.", font=F(20, "xb"), fill=(120, 88, 20))
    d.multiline_text((66, y + 58), "올리는 시각만 나누면 됩니다.\n하루 최대 2편 — 나머지는 다음 날로\n예약해 두면 발행이 고르게 이어집니다.", font=F(17, "r"), fill=(120, 88, 20), spacing=8)
    d.text((48, H - 46), "예약은 글을 다 쓴 뒤 이 패널에서 [예약]을 고르고 날짜·시간을 넣습니다.", font=F(15, "r"), fill=MUTED)

    def S(b):
        ox, oy = crop[0], crop[1]
        sc = 760 / (crop[2] - crop[0])
        return (CX + int((b[0] - ox) * sc), CY + int((b[1] - oy) * sc),
                CX + int((b[2] - ox) * sc), CY + int((b[3] - oy) * sc))

    def P(b):
        q = S((b[0], b[1], b[0], b[1]))
        return q[0], q[1]

    mark(d, S((1464, 54, 1880, 104)), 1, BLUE)
    mark(d, S((1464, 152, 1880, 236)), 2, BLUE)
    mark(d, S((1480, 212, 1882, 318)), 3, RED, badge_xy=P((1468, 232)))
    mark(d, S((1464, 368, 1880, 452)), 4, BLUE)
    mark(d, S((1464, 486, 1842, 612)), 5, RED)
    mark(d, S((1748, 622, 1884, 686)), 6, RED, badge_xy=P((1738, 612)))

    return build(os.path.join(OUT, "fig10-reserve.png"),
                 "예약 발행 — 실제 발행 설정 패널에서 예약 시각 지정하기",
                 "3장 · 그림 10 · 실제 캡처", im,
                 [(1, BLUE, "카테고리 — 새 5개 구조 중 맞는 폴더를 고르고 발행합니다."),
                  (2, BLUE, "공개 설정 — 정보글은 전체공개. 비공개·이웃공개·서로이웃공개는 검색 노출에서 빠집니다."),
                  (3, RED, "발행 설정 — 검색허용 체크(필수), 댓글·공감 허용, 블로그/카페 공유 링크 허용. 외부 공유 허용은 비워 둡니다."),
                  (4, BLUE, "태그 편집 — 10개 내외. 학교·과목·시험 이름 위주로."),
                  (5, RED, "발행 시간 → [예약]을 고르면 날짜·시간 칸이 열리고 ‘설정한 시간으로 예약 발행됩니다’ 안내가 붙습니다. 캡처는 2026. 12. 18. 15:30 예시입니다."),
                  (6, RED, "[발행]을 누르면 예약 확정. 3장의 표대로 월~금 다섯 칸을 나눠 예약하면 됩니다.")],
                 FOOT + " · 실제 관리자 화면",
                 source="출처: blog.naver.com/myunginbm 관리자 PC — 스마트에디터 ONE 발행 설정 패널 (2026-12-18 캡처)")


# ================================================================ 그림 12 (4장)
def f12():
    W = 1500
    PW = 724
    GAP = 24
    LX, RX = 14, 14 + PW + GAP
    LAB = 34
    # 06: 파일명 가림(블러 + 라벨)
    a_src = Image.open(C06).convert("RGB").crop((0, 0, 900, 1080))
    blur = a_src.crop((312, 798, 846, 924)).filter(ImageFilter.GaussianBlur(10))
    a_src.paste(blur, (312, 798))
    ad = ImageDraw.Draw(a_src)
    rr(ad, (330, 838, 700, 886), r=10, fill=(255, 255, 255), outline=(170, 178, 190), width=2)
    ad.text((515, 862), "첨부파일 2건 — 파일명 가림", font=F(20, "sb"), fill=(110, 118, 130), anchor="mm")
    a_img = a_src.resize((PW, round(1080 * PW / 900)), Image.LANCZOS)
    b_img = crop_scaled(C17, (0, 0, 900, 1080), PW)
    row_h = LAB + max(a_img.size[1], b_img.size[1])
    H = row_h
    im = Image.new("RGB", (W, H), (244, 246, 249))
    d = ImageDraw.Draw(im)
    set_img(im)
    label_strip(d, (LX, 0), "A · 기본정보 탭 — 업체명·업종·사업자등록증", 18)
    label_strip(d, (RX, 0), "B · 부가정보 탭 — 시설·주차·동반 안내", 18)
    im.paste(a_img, (LX, LAB))
    im.paste(b_img, (RX, LAB))
    d.rectangle([LX, LAB, LX + PW - 1, LAB + a_img.size[1] - 1], outline=(206, 212, 222), width=1)
    d.rectangle([RX, LAB, RX + PW - 1, LAB + b_img.size[1] - 1], outline=(206, 212, 222), width=1)

    def M(A, ox, oy):
        sc = PW / 900.0
        def f(b, base_x):
            return (base_x + int((b[0] - ox) * sc), LAB + int((b[1] - oy) * sc),
                    base_x + int((b[2] - ox) * sc), LAB + int((b[3] - oy) * sc))
        return lambda b: f(b, LX if A else RX)

    A = M(True, 0, 0)
    B = M(False, 0, 0)

    def P(base_x):
        sc2 = PW / 900.0
        def g(b):
            return (base_x + int(b[0] * sc2), LAB + int(b[1] * sc2))
        return g

    PA = P(LX)
    PB = P(RX)

    # A — 기본정보
    mark(d, A((282, 92, 352, 126)), 1, BLUE)
    mark(d, A((306, 338, 852, 402)), 2, RED, badge_xy=PA((292, 370)))
    mark(d, A((306, 632, 852, 690)), 3, BLUE, badge_xy=PA((292, 662)))
    mark(d, A((306, 742, 852, 928)), 4, RED, badge_xy=PA((292, 780)))
    mark(d, A((2, 96, 236, 662)), 5, BLUE)
    # B — 부가정보
    mark(d, B((372, 92, 452, 126)), 6, BLUE)
    mark(d, B((304, 396, 840, 548)), 7, RED, badge_xy=PB((292, 398)))
    mark(d, B((306, 638, 832, 694)), 8, BLUE, badge_xy=PB((292, 640)))
    mark(d, B((306, 808, 832, 864)), 9, BLUE, badge_xy=PB((292, 810)))
    mark(d, B((306, 966, 832, 1078)), 10, RED, badge_xy=PB((292, 968)))

    return build(os.path.join(OUT, "fig12-place-admin.png"),
                 "스마트플레이스 사업주센터 — 실제 기본정보·부가정보 탭",
                 "4장 · 그림 12 · 실제 캡처", im,
                 [(1, BLUE, "탭: 기본정보 · 부가정보 · 가격정보 · 휴무일·운영시간. 업체 정보의 기본이 여기 있습니다."),
                  (2, RED, "업체명 ‘대치명인학원 백마캠퍼스’(12/30자) — 플레이스에 보이는 이름 그대로입니다."),
                  (3, BLUE, "업종 ‘입시교육-일반’ — 카테고리(인기도)의 기준입니다. 검색 아이콘으로 바꿀 수 있습니다."),
                  (4, RED, "사업자등록증 외 증빙서류 — 2건이 첨부되어 있습니다(파일명은 가림 처리). [파일첨부]로 추가·교체합니다."),
                  (5, BLUE, "왼쪽 메뉴: 업체정보 · 예약 · 스마트콜 · 마케팅 · 리뷰 · 통계 · 비즈니스 스쿨 · 금융지원 · 솔루션 · 문의 채널. 리뷰 답글은 ‘리뷰’, 예약·스마트콜은 각 메뉴에서 봅니다."),
                  (6, BLUE, "부가정보 탭 — 고객이 보는 시설·주차·동반 안내를 채우는 곳입니다."),
                  (7, RED, "제공하는 시설 — 칩을 눌러 복수 선택. 지금은 ‘남/녀 화장실 구분’만 선택되어 있습니다. 무선 인터넷·대기공간·예약 등 실제로 있는 것만 채웁니다."),
                  (8, BLUE, "반려동물 동반이 가능한가요? — [동반 가능] / [불가] 중 하나를 골라야 합니다."),
                  (9, BLUE, "노키즈존을 운영하고 계신가요? — [노키즈존 운영] / [해당없음] 중 하나."),
                  (10, RED, "주차가 가능한가요? — [가능](선택됨) → [유료] / [무료](선택됨). 학부모가 가장 먼저 찾는 정보입니다.")],
                 FOOT + " · 실제 관리자 화면",
                 source="출처: new.smartplace.naver.com 사업주센터 — 기본정보·부가정보 탭 (2026-12-18, 대치명인학원 백마캠퍼스 계정)")


# ================================================================ 그림 13 (4장)
def f13():
    crop = (410, 10, 1500, 700)
    im = crop_scaled(C07, crop, 1500)
    set_img(im)
    d = ImageDraw.Draw(im)
    sc = 1500 / (crop[2] - crop[0])

    def S(b):
        return (int((b[0] - crop[0]) * sc), int((b[1] - crop[1]) * sc),
                int((b[2] - crop[0]) * sc), int((b[3] - crop[1]) * sc))

    def P(b):
        q = S((b[0], b[1], b[0], b[1]))
        return q[0], q[1]

    mark(d, S((416, 80, 645, 118)), 1, BLUE, badge_xy=P((430, 74)))
    mark(d, S((436, 308, 1470, 372)), 2, RED)
    mark(d, S((496, 584, 712, 612)), 3, BLUE)
    mark(d, S((496, 642, 1244, 676)), 4, RED)
    mark(d, S((1248, 642, 1330, 676)), 5, RED, badge_xy=P((1334, 634)))
    mark(d, S((1190, 18, 1350, 58)), 6, BLUE, badge_xy=P((1178, 18)))
    mark(d, S((1360, 18, 1480, 56)), 7, BLUE, badge_xy=P((1348, 18)))

    return build(os.path.join(OUT, "fig13-searchadvisor.png"),
                 "네이버 서치어드바이저 웹마스터 도구 — 실제 사이트 목록과 소유확인 현황",
                 "4장 · 그림 13 · 실제 캡처", im,
                 [(1, BLUE, "탭: 사이트 관리 · 간단체크 · 도구 설정. 지금은 ‘사이트 관리’에서 사이트를 등록합니다."),
                  (2, RED, "사이트 등록 입력칸 — 주소를 넣고 Enter. 최대 100개 사이트까지 등록할 수 있습니다."),
                  (3, BLUE, "https://baekma.tistory.com — 등록 완료(등록일 26.11.10). 이 사이트에 사이트맵·RSS를 제출합니다."),
                  (4, RED, "https://bm.myunginedu.co.kr — 학원 홈페이지 주소. 아직 ‘소유확인’이 끝나지 않았습니다."),
                  (5, RED, "[소유확인 진행]을 눌러 안내(HTML 태그·DNS 등)에 따라 확인을 마쳐야 이 사이트의 요청·검증 메뉴가 열립니다."),
                  (6, BLUE, "웹마스터 가이드 — 로그인 없이도 읽을 수 있는 공식 기준서(콘텐츠 5원칙 등)."),
                  (7, BLUE, "로그인된 계정 ‘백마명인학원’. 오른쪽 전원 아이콘으로 로그아웃합니다.")],
                 FOOT + " · 실제 관리자 화면",
                 source="출처: searchadvisor.naver.com 웹마스터 도구 — 사이트 관리 화면 (2026-12-18, 백마명인학원 계정)")


# ================================================================ 그림 14 (4장)
def f14():
    """그림 14 — 실제 캡처 2패널: A(09 요청 펼침, 상단 '사이트 관리' 탭·요약 화면 포함) + B(10 검증 펼침).
    진입 경로(사이트 관리 탭 → 사이트 클릭 → 왼쪽 메뉴)가 보이도록 09를 통째로 크게 얹는다.
    실제 캡처에 없는 화면·숫자는 그리지 않고 번호·박스·범례만 얹는다."""
    W = 1500
    AW, BW, GAP, LAB = 950, 490, 20, 34
    cropA = (395, 0, 1500, 778)      # 1105 x 778 — 헤더·탭·도메인 상자·왼쪽 메뉴·요약 본문
    cropB = (405, 340, 700, 745)     # 295 x 405 — 왼쪽 메뉴의 '검증' 펼침 부분
    A = crop_scaled(C09, cropA, AW)
    B = crop_scaled(C10, cropB, BW)
    AX = (W - (AW + GAP + BW)) // 2   # 20
    BX = AX + AW + GAP                # 990
    BH = max(A.size[1], B.size[1])
    im = Image.new("RGB", (W, LAB + BH + 8), (244, 246, 249))
    d = ImageDraw.Draw(im)
    set_img(im)
    label_strip(d, (AX, 0), "A · 요청 펼침 — 등록 사이트 https://baekma.tistory.com의 왼쪽 메뉴", 17)
    label_strip(d, (BX, 0), "B · 검증 펼침", 17)
    im.paste(A, (AX, LAB))
    im.paste(B, (BX, LAB))
    d.rectangle([AX, LAB, AX + AW - 1, LAB + A.size[1] - 1], outline=(206, 212, 222), width=1)
    d.rectangle([BX, LAB, BX + BW - 1, LAB + B.size[1] - 1], outline=(206, 212, 222), width=1)

    sa = AW / (cropA[2] - cropA[0])
    sb = BW / (cropB[2] - cropB[0])

    def MA(b):
        return (AX + int((b[0] - cropA[0]) * sa), LAB + int((b[1] - cropA[1]) * sa),
                AX + int((b[2] - cropA[0]) * sa), LAB + int((b[3] - cropA[1]) * sa))

    def MB(b):
        return (BX + int((b[0] - cropB[0]) * sb), LAB + int((b[1] - cropB[1]) * sb),
                BX + int((b[2] - cropB[0]) * sb), LAB + int((b[3] - cropB[1]) * sb))

    def mid_y(box):
        return (box[1] + box[3]) // 2

    def right_badge(box, gap=17):
        return (box[2] + gap, mid_y(box))

    # --- A 패널 (09: 요청 펼침) ---
    b_tab = MA((424, 86, 517, 130))            # 상단 '사이트 관리' 탭
    mark(d, b_tab, 10, RED, badge_xy=((b_tab[0] + b_tab[2]) // 2, b_tab[1] - 12))
    b_list = MA((1334, 190, 1450, 236))        # [목록보기] 버튼
    mark(d, b_list, 11, BLUE)
    b_req = MA((437, 393, 677, 448))           # 요청 (펼침)
    mark(d, b_req, 1, RED)
    b_collect = MA((452, 462, 560, 502))       # 웹페이지 수집
    mark(d, b_collect, 2, BLUE, badge_xy=right_badge(b_collect))
    b_exclude = MA((452, 512, 590, 552))       # 웹페이지 검색 제외
    mark(d, b_exclude, 3, BLUE, badge_xy=right_badge(b_exclude))
    b_rss = MA((452, 558, 535, 598))           # RSS 제출
    mark(d, b_rss, 4, BLUE, badge_xy=right_badge(b_rss))
    b_sitemap = MA((452, 608, 560, 648))       # 사이트맵 제출
    mark(d, b_sitemap, 5, RED, badge_xy=right_badge(b_sitemap))

    # --- B 패널 (10: 검증 펼침) ---
    b_val = MB((437, 452, 677, 506))           # 검증 (펼침)
    mark(d, b_val, 6, RED)
    b_status = MB((452, 516, 570, 556))        # 문서 상태 확인
    mark(d, b_status, 7, BLUE, badge_xy=right_badge(b_status))
    b_url = MB((452, 564, 540, 606))           # URL 검사
    mark(d, b_url, 8, BLUE, badge_xy=right_badge(b_url))
    b_robots = MB((452, 616, 545, 656))        # robots.txt
    mark(d, b_robots, 9, BLUE, badge_xy=right_badge(b_robots))

    return build(os.path.join(OUT, "fig14-wmt.png"),
                 "네이버 서치어드바이저 웹마스터 도구 — 실제 ‘요청’·‘검증’ 메뉴와 진입 경로",
                 "4장 · 그림 14 · 실제 캡처", im,
                 [(1, RED, "요청 — 펼치면 4개: 웹페이지 수집 / 웹페이지 검색 제외 / RSS 제출 / 사이트맵 제출."),
                  (2, BLUE, "웹페이지 수집 — 페이지 주소를 하나 넣어 수집을 요청하는 메뉴입니다."),
                  (3, BLUE, "웹페이지 검색 제외 — 검색 결과에서 빼거나 수집하지 않을 경로를 지정합니다."),
                  (4, BLUE, "RSS 제출 — https://baekma.tistory.com/rss 를 넣으면 새 글 주소를 로봇이 빨리 받아 갑니다."),
                  (5, RED, "사이트맵 제출 — https://baekma.tistory.com/sitemap.xml 을 넣습니다(티스토리 사이트맵은 자동 갱신)."),
                  (6, RED, "검증 — 펼치면 3개: 문서 상태 확인 / URL 검사 / robots.txt."),
                  (7, BLUE, "문서 상태 확인 — 요청한 주소가 수집·색인됐는지 확인하는 메뉴입니다."),
                  (8, BLUE, "URL 검사 — 페이지 주소 하나를 넣어 색인 상태를 확인합니다."),
                  (9, BLUE, "robots.txt — 사이트의 robots.txt 설정 내용을 확인합니다."),
                  (10, RED, "상단 ‘사이트 관리’ 탭 — 그림 13의 사이트 목록이 여기 있습니다. 목록에서 사이트를 클릭해 들어오면 왼쪽 메뉴가 나옵니다."),
                  (11, BLUE, "[목록보기] — 다른 사이트로 바꾸거나 사이트 목록으로 돌아갑니다. 이 화면은 https://baekma.tistory.com 기준입니다."),
                  (None, TEAL, "진입 경로: searchadvisor.naver.com 로그인 → 웹마스터 도구 → 상단 ‘사이트 관리’ 탭 → 사이트 목록에서 사이트 클릭 → 왼쪽 ‘요청’·‘검증’ 펼침."),
                  (None, MUTED, "‘요청’·‘검증’ 메뉴는 소유확인이 끝난 사이트에서만 보입니다. bm.myunginedu.co.kr은 아직 ‘소유확인 진행’ 전이라 보이지 않습니다.")],
                 FOOT + " · 실제 관리자 화면",
                 source="출처: searchadvisor.naver.com 웹마스터 도구 — https://baekma.tistory.com 의 요약 화면에서 ‘요청’ 펼침(A)·‘검증’ 펼침(B) (2026-12-18, 백마명인학원 계정)")


# ================================================================ 그림 16 (4장)
def f16():
    crop = (0, 0, 1920, 1140)
    im = crop_scaled(C12, crop, 1500)
    set_img(im)
    d = ImageDraw.Draw(im)
    s = 1500 / 1920.0

    def S(b):
        return tuple(int(v * s) for v in b)

    mark(d, S((528, 622, 932, 678)), 1, RED, label="여기서 시작 →", label_side="left")
    mark(d, S((536, 458, 916, 548)), 2, BLUE)
    mark(d, S((526, 716, 936, 1024)), 3, BLUE)
    mark(d, S((1716, 12, 1902, 60)), 4, BLUE)

    return build(os.path.join(OUT, "fig16-searchconsole.png"),
                 "Google Search Console — 등록된 사이트가 없을 때의 실제 첫 화면",
                 "4장 · 그림 16 · 실제 캡처", im,
                 [(1, RED, "[웹사이트 추가] — 등록된 사이트(속성)가 없을 때 나오는 첫 화면의 시작 버튼입니다. 누르면 URL 접두어(https://baekma.tistory.com)를 입력하는 칸이 열립니다."),
                  (2, BLUE, "‘Google 검색에서 실적을 추적하고 개선하세요’ — 아직 속성이 0개라는 뜻입니다."),
                  (3, BLUE, "‘신규 플랫폼 계정 또는 채널’의 Instagram·TikTok·X·YouTube는 블로그와 관계없습니다. 학원은 [웹사이트 추가]를 씁니다."),
                  (4, BLUE, "오른쪽 위 아이콘 — 구글 계정으로 로그인된 상태입니다(맨 오른쪽이 계정)."),
                  (None, TEAL, "다음 순서: 웹사이트 추가 → URL 입력 → 소유 확인(HTML 태그·DNS) → Sitemaps에 sitemap.xml 제출 → URL 검사.")],
                 FOOT + " · 실제 관리자 화면",
                 source="출처: search.google.com/search-console 실제 첫 화면 (2026-12-18, 구글 계정 로그인 상태)")


# ================================================================ 그림 18 (5장)
def f18():
    W = 1500
    lc = (570, 0, 1350, 1080)
    rc = (570, 0, 1350, 1040)
    PW = 720
    left = crop_scaled(C11, lc, PW)     # 720 x 997
    right = crop_scaled(C16, rc, PW)    # 720 x 960
    H = max(left.size[1], right.size[1]) + 4
    im = Image.new("RGB", (W, H), (244, 246, 249))
    d = ImageDraw.Draw(im)
    set_img(im)
    LX, RX = 24, 1500 - 24 - PW
    im.paste(left, (LX, 0))
    im.paste(right, (RX, 0))
    d.rectangle([LX, 0, LX + PW - 1, left.size[1] - 1], outline=(206, 212, 222), width=1)
    d.rectangle([RX, 0, RX + PW - 1, right.size[1] - 1], outline=(206, 212, 222), width=1)

    sc = PW / 780.0

    def L(b):
        if len(b) == 2:
            b = (b[0], b[1], b[0], b[1])
        return (LX + int((b[0] - 570) * sc), int(b[1] * sc),
                LX + int((b[2] - 570) * sc), int(b[3] * sc))

    def R(b):
        if len(b) == 2:
            b = (b[0], b[1], b[0], b[1])
        return (RX + int((b[0] - 570) * sc), int(b[1] * sc),
                RX + int((b[2] - 570) * sc), int(b[3] * sc))

    # 왼쪽 — 유입검색어 분석
    mark(d, L((952, 78, 1318, 124)), 1, RED)                 # 유입검색어 분석 탭
    mark(d, L((876, 24, 1032, 54)), 2, BLUE, badge_xy=L((1040, 24))[0:2])   # 날짜
    mark(d, L((586, 232, 1318, 310)), 3, RED)                # 채널 조회수 751 검색 유입 33.65%
    mark(d, L((586, 308, 1318, 466)), 4, BLUE)  # 브랜드 상위 3
    mark(d, L((586, 466, 1318, 846)), 5, RED)  # 비브랜드
    # 오른쪽 — 유입경로
    mark(d, R((592, 238, 962, 284)), 6, RED)
    mark(d, R((586, 333, 1318, 392)), 7, BLUE)
    mark(d, R((586, 392, 1318, 446)), 8, RED)
    mark(d, R((586, 500, 1318, 556)), 8, RED)
    mark(d, R((586, 664, 1318, 718)), 9, BLUE)
    mark(d, R((586, 820, 1318, 876)), 9, BLUE)
    mark(d, R((822, 60, 1058, 105)), 10, BLUE)
    mark(d, R((846, 128, 934, 168)), 10, BLUE)

    return build(os.path.join(OUT, "fig18-creator-advisor.png"),
                 "크리에이터 어드바이저 — 실제 유입검색어 분석과 유입경로 (2026. 12. 17. 기준)",
                 "5장 · 그림 18 · 실제 캡처", im,
                 [(1, RED, "유입검색어 분석 탭 — 2026. 12. 17. 하루 기준 화면입니다."),
                  (2, BLUE, "기준일 — 화살표로 날짜를 넘기며 일별로 봅니다."),
                  (3, RED, "채널 조회수 751 · 검색 유입 33.65% — 이날 조회수 751회 가운데 1/3이 검색에서 왔습니다."),
                  (4, BLUE, "유입검색어 상위 3개: 백마명인학원 5.29% · 백마 명인 학원 1.20% · 백마명인학원 방동진 1.20%. 모두 학원 이름(브랜드) 검색입니다."),
                  (5, RED, "비브랜드 검색어: 고양외고 기말고사 수학 0.72% · 저현고 기말 영어 0.72% · 고양국제고 기말 0.48% · 고양국제고 면접 메가커피 0.48% · 고양국제고 생도수학 0.48% (대치명인 백승주·황승훈은 강사명). 아직 비중이 1% 미만 — 1장의 ‘학교×과목’ 제목을 쓰면 이 줄이 늘어납니다."),
                  (6, RED, "유입경로 탭 — ‘어디서 들어왔나’를 보는 화면입니다."),
                  (7, BLUE, "네이버 블로그_모바일 40.87% — 블로그 안에서 다음 글로 온 비중이 가장 큽니다."),
                  (8, RED, "네이버 통합검색_모바일 22.12% + PC 8.17% = 30.3% — 스마트블록·AI 브리핑이 있는 검색 결과 경로입니다."),
                  (9, BLUE, "Google 1.20% · Bing 0.24% — 네이버 밖 유입은 아직 1.5% 안팎입니다(티스토리·Search Console이 필요한 이유)."),
                  (10, BLUE, "채널 ‘대치명인학원 백마캠퍼스’ · 상단 탭: 홈 / 통합 데이터 / 유입분석 / 리워드 / 트렌드 / 비즈니스.")],
                 FOOT + " · 실제 관리자 화면",
                 source="출처: creator-advisor.naver.com — 유입분석(유입검색어 분석·유입경로), 2026-12-17 기준, 대치명인학원 백마캠퍼스 채널 (2026-12-18 캡처)")


if __name__ == "__main__":
    which = sys.argv[1:] or ["8", "9", "10", "12", "13", "14", "16", "18"]
    fns = {"8": f08, "9": f09, "10": f10, "12": f12, "13": f13, "14": f14, "16": f16, "18": f18}
    for k in which:
        out = fns[k]()
        print("ok", out)
