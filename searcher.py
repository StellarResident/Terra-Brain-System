from loader import load_all_documents
from chunker import build_chunks

# ==================================================
# 조각 목록에서 단어가 들어 있는 조각만 골라서 돌려주는 함수
# ==================================================
def search(chunks, keyword):
    results = []
    for chunk in chunks:
        if keyword.lower() in chunk["text"].lower():
            results.append(chunk)
    return results


# ==================================================
# 조각의 점수를 계산하는 함수
# ==================================================
def score_chunk(text, query):
    score = 0
    for word in query.split():
        if word.lower() in text.lower():
            score += 1
    return score


# ==================================================
# 조각 목록에서 단어가 들어 있는 조각만 골라서 점수와 함께 돌려주는 함수   
# ==================================================
def search_scored(chunks, query):
    results = []
    for chunk in chunks:
        score = score_chunk(chunk["text"], query)
        if score > 0:
            results.append({"source": chunk["source"], "index": chunk["index"], "text": chunk["text"], "score": score})
    return results


# =================================================
# 조각 목록에서 단어를 키로 하여 인덱스를 만들어 돌려주는 함수
# =================================================
def build_index(chunks):
    index = {}
    for i, chunk in enumerate(chunks):
        for word in chunk["text"].lower().split():
            word = word.strip('.,!?()[]{}"\'')
            if not word:
                continue
            if word not in index:
                index[word] = []
            if i not in index[word]:
                index[word].append(i)
    return index


# ==================================================
# 주어진 단어로 시작하는 모든 키를 찾아 인덱스 목록을 돌려주는 함수
# ==================================================
def lookup(index, word):
    if not word:
        return []
    results = []
    for key in index.keys():
        if key.startswith(word.lower()):
            for i in index[key]:
                if i not in results:
                    results.append(i)
    return results


# ==================================================
# 주어진 쿼리에 대해 상위 N개의 검색 결과를 돌려주는 함수
# ==================================================
def search_top(chunks, index, query, top_n=3):
    scores = {}
    for word in query.split():
        for i in lookup(index, word):
            scores[i] = scores.get(i, 0) + 1         
    return sorted([{"source": chunks[i]["source"], "index": chunks[i]["index"], "text": chunks[i]["text"], "score": scores[i]} for i in scores], key=lambda x: x["score"], reverse=True)[:top_n]
