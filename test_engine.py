import os

from engine import setup_engine
from searcher import lookup, search_top
from chunker import split_into_chunks


# 테스트 전체가 같이 쓰는 재료. 1단계 때의 문서 5개를 test_docs/ 에 따로 두고 쓴다 (docs/ 는 계속 늘어나서 숫자가 바뀌므로).
# 문서를 읽고 색인을 만드는 건 여기서 딱 한 번만 한다.
chunks, index = setup_engine(os.path.join(os.path.dirname(os.path.abspath(__file__)), "test_docs"))


# ==================================================
# 역할 1 — 재료가 제대로 만들어졌는지 (조각 개수, 색인 단어 개수)
# ==================================================
def test_setup_개수():
    # docs 문서 5개 x 문단 3개 = 조각 15개
    assert len(chunks) == 15
    # 색인에 들어간 서로 다른 단어(키)가 287개
    assert len(index) == 287


# ==================================================
# 역할 2 — lookup: 단어로 조각 번호를 찾는 기능
# ==================================================
def test_lookup_조사():
    # 문서에는 "ttl이"로 적혀 있지만 "ttl"로도 찾아져야 한다
    assert lookup(index, "ttl") == [2]


def test_lookup_대문자():
    # 색인은 소문자로 만들어져 있어서, 대문자로 찾아도 같은 결과가 나와야 한다
    assert lookup(index, "TTL") == [2]


def test_lookup_없는단어():
    # 문서에 없는 단어는 빈 목록 (None이나 에러가 아니라)
    assert lookup(index, "바나나") == []


def test_lookup_빈글자():
    # 빈 글자는 startswith("")가 전부 참이라 모든 조각이 걸리므로, 따로 막아둔 규칙
    assert lookup(index, "") == []


def test_lookup_번호중복없음():
    # "서버"로 시작하는 키가 여러 개(서버에, 서버는 ...)여도 같은 번호는 한 번만 나와야 한다
    result = lookup(index, "서버")
    # 순서는 정해져 있지 않으니, 정렬해서 비교한다
    assert sorted(result) == [1, 3, 7, 8, 9]


# ==================================================
# 역할 3 — search_top: 질문으로 점수 높은 조각을 뽑는 기능
# ==================================================
def test_search_top_두단어():
    results = search_top(chunks, index, "TTL 캐시")

    # 결과가 정확히 2개여야 한다 (TTL이나 캐시가 들어간 조각이 딱 2개뿐이라서)
    assert len(results) == 2

    # 1등: network_dns.txt 의 조각 2 — TTL과 캐시가 둘 다 있어서 2점
    assert results[0]["source"] == "network_dns.txt"
    assert results[0]["index"] == 2
    assert results[0]["score"] == 2

    # 2등: network_dns.txt 의 조각 1 — 캐시만 있어서 1점
    assert results[1]["source"] == "network_dns.txt"
    assert results[1]["index"] == 1
    assert results[1]["score"] == 1


def test_search_top_없는단어():
    # 아무 조각에도 없는 단어면 빈 목록
    assert search_top(chunks, index, "바나나") == []


def test_search_top_일부만있는질문():
    # "TTL"만 문서에 있고 "바나나"는 없다. 있는 단어로는 찾아야 한다 (전부 포기하면 안 됨)
    results = search_top(chunks, index, "TTL 바나나")
    assert len(results) == 1
    assert results[0]["index"] == 2
    assert results[0]["score"] == 1


def test_search_top_상위3개():
    results = search_top(chunks, index, "서버 dns 캐시 ttl")
    # 상위 3개까지만 돌려준다 (top_n 기본값)
    assert len(results) <= 3
    # 1등과 2등은 단어 3개가 걸려 3점. 3점 동점인 조각의 순서는 정해두지 않았으니 점수만 본다
    assert results[0]["score"] == 3
    assert results[1]["score"] == 3
    # 점수는 큰 순서대로 나와야 한다
    scores = [r["score"] for r in results]
    assert scores == sorted(scores, reverse=True)


def test_search_top_빈질문():
    # 아무것도 안 쓰거나 공백만 쓰면 빈 목록
    assert search_top(chunks, index, "") == []
    assert search_top(chunks, index, "   ") == []


# ==================================================
# 역할 4 — split_into_chunks: 글을 문단 조각으로 쪼개는 기능
# ==================================================
# 문서를 읽을 필요 없이, 글자를 직접 만들어 넣어서 함수 하나만 따로 확인한다.
def test_split_into_chunks_빈문단제외():
    # a, 빈 줄 3개, b -> 빈 조각 없이 ["a", "b"]
    assert split_into_chunks("a\n\n\n\nb") == ["a", "b"]


def test_split_into_chunks_줄바꿈정리():
    # 문단 안의 줄바꿈은 공백 하나로 합쳐진다
    assert split_into_chunks("안녕\n반가워") == ["안녕 반가워"]


# ==================================================
# 역할 5 — build_index 로 만든 색인에 같은 번호가 두 번 들어 있지 않은지
# ==================================================
def test_index_번호중복없음():
    for word, numbers in index.items():
        for number in numbers:
            # 이 번호가 이 단어의 목록에 정확히 한 번만 있어야 한다
            assert numbers.count(number) == 1, f"{word} 의 목록에 {number} 가 중복"


# ==================================================
# 역할 6 — 위의 테스트를 전부 차례로 실행하고, 이름과 함께 통과를 알려준다
# ==================================================
# 새 테스트를 만들면 이 목록에도 꼭 넣어야 실행된다 (안 넣으면 조용히 건너뜀)
if __name__ == "__main__":
    tests = [
        test_setup_개수,
        test_lookup_조사,
        test_lookup_대문자,
        test_lookup_없는단어,
        test_lookup_빈글자,
        test_lookup_번호중복없음,
        test_search_top_두단어,
        test_search_top_없는단어,
        test_search_top_일부만있는질문,
        test_search_top_상위3개,
        test_search_top_빈질문,
        test_split_into_chunks_빈문단제외,
        test_split_into_chunks_줄바꿈정리,
        test_index_번호중복없음,
    ]
    for test in tests:
        test()
        print(f"{test.__name__} 통과")
    print(f"\n전부 통과 ({len(tests)}개)")
