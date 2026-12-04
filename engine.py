from chunker import build_chunks
from searcher import build_index, search_top

# ==================================================
# 문서를 읽고 쪼개서 색인까지 만들어 돌려주는 함수
# ==================================================
def setup_engine(folder):
    chunks = build_chunks(folder)
    index = build_index(chunks)
    return chunks, index

# ==================================================
# 결과 표시 함수
# ==================================================
def show_results(results):
    if not results:
        print("관련된 내용을 찾지 못했어요.\n")
        return
    for result in results:
        print(f"출처: {result['source']}, 조각: {result['index']}, 점수: {result['score']}")
        print(f"내용: {result['text'][:60]}...\n")


# ==================================================
# 메인 함수
# ==================================================
def main():
    chunks, index = setup_engine("docs")
    while True:
        query = input("검색어를 입력하세요 (종료하려면 'exit' 또는 'q' 입력): ").strip()
        if query.lower() == "exit" or query.lower() == "q":
            break
        if query == "":
            print("검색어를 입력해주세요.\n")
            continue
        results = search_top(chunks, index, query)
        show_results(results)


if __name__=="__main__":
    main()