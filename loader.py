import os


# ==================================================
# 파일 경로를 받아서 파일을 읽어오는 함수
# ==================================================
def load_document(path):
    # 윈도우 기본값(cp949)으로 파일을 읽으면 한글이 깨지므로 utf-8로 인코딩하여 읽어옴.
    with open(path, "r", encoding="utf-8") as file:
        content = file.read()
        # 출력 및 저장은 부르는 쪽이 정하게 함.
        return content

    
# ==================================================
# 파일 경로를 받아서 파일 전부를 읽어오는 함수
# ==================================================
def load_all_documents(folder):
    documents = []
    for filename in os.listdir(folder):
        if filename.endswith(".txt"):
            path = os.path.join(folder, filename)
            content = load_document(path)
            documents.append({"name": filename, "text": content})
    return documents
