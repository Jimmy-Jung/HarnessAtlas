"""JunyoungJung · 2026-12-16 · 정책 문서에서 위치와 보상 조건 구분하기"""
DOCS = [
    ("D1", "일반", "이전", "배송 지연 보상은 하루 뒤 검토"),
    ("D2", "일반", "현재", "배송 지연 보상은 이틀 뒤 검토"),
    ("D3", "특급", "현재", "배송 지연 보상은 당일 검토"),
]


def retrieve(query, service):
    terms = set(query.split())
    eligible = [row for row in DOCS if row[1:3] == (service, "현재")]
    ranked = [(len(terms & set(row[3].split())), row) for row in eligible]
    score, best = max(ranked, default=(0, None))
    return best if score >= 2 else None


if __name__ == "__main__":
    for query, service in [("배송 지연 보상", "일반"), ("배송 지연 보상", "특급"),
                           ("지금 위치", "일반"), ("배송 지연 보상", "해외")]:
        print(query, service, "→", retrieve(query, service))
