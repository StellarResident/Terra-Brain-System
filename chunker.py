from loader import load_document, load_all_documents


# ==================================================
# 글자를 받아서 텍스트를 문단 단위로 분할하는 함수
# ==================================================
def split_into_chunks(text):
    # 문단을 기준으로 텍스트를 분할
    paragraphs = text.split('\n\n')  # 문단 단위로 분할
    chunks = []
    for paragraph in paragraphs:
        # 문단 내에서 줄바꿈을 제거하고 공백을 정리
        cleaned_paragraph = ' '.join(paragraph.split())
        if cleaned_paragraph:  # 빈 문단은 제외
            chunks.append(cleaned_paragraph)
    return chunks


# ==================================================
# 문서 전부를 읽고 쪼개서, 꼬리표가 붙은 조각 목록을 만드는 함수
# ==================================================
def build_chunks(folder):
    documents = load_all_documents(folder)
    all_chunks = []
    for doc in documents:
        chunks = split_into_chunks(doc["text"])
        for i, chunk in enumerate(chunks):
            all_chunks.append({"source": doc["name"], "index": i, "text": chunk})
    return all_chunks
