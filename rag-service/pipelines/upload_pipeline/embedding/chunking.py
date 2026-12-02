from langchain_text_splitters import RecursiveCharacterTextSplitter


def chunk(text: str, size: int = 1000, overlap: int = 100) -> list[str]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    return splitter.split_text(text)
