import re
from llama_index.core import Document
from llama_index.core.text_splitter import SentenceSplitter
from llama_index.readers.web import SimpleWebPageReader
from typing import List

from typing import List
import os

from llama_index.core import (
    VectorStoreIndex,
    StorageContext,
    Settings,
    Document,
    load_index_from_storage,
)
from llama_index.core.embeddings import BaseEmbedding

from llama_index.readers.web import SimpleWebPageReader

from llama_index.core import VectorStoreIndex
from llama_index.core.response_synthesizers import get_response_synthesizer


class LocalStorageVectorDatabse:
    def __init__(self, storage_base_path: str):
        self.storage_base_path = storage_base_path
        self.index: VectorStoreIndex = None

    def create_index(self, embed_model: BaseEmbedding, nodes: List[Document]):
        """Cria embeddings a partir de documentos"""
        if os.path.exists(self.storage_base_path):
            return self.load_index_as_retriver(
                embed_model=embed_model, k=3, storage_path=self.storage_base_path
            )

        Settings.embed_model = embed_model
        # storage_context = StorageContext.from_defaults(persist_dir=self.storage_base_path)
        self.index = VectorStoreIndex(nodes=nodes)

        self.index.storage_context.persist(persist_dir=self.storage_base_path)
        return self.index.as_retriever(similarity_top_k=3)

    def get_index(self) -> VectorStoreIndex:
        """Retorna o index."""
        return self.index

    def get_index_as_retriever(self, k: int):
        """Retorna o index para realização de busca."""
        if self.index:
            return self.index.as_retriever(similarity_top_k=k)

    def verify_if_index_exists(self, storage_path=None) -> bool:
        """Verifica se o index já existe."""
        if os.path.exists(self.storage_base_path):
            return True
        return False

    def load_index_as_retriver(
        self, embed_model: BaseEmbedding, k: str, storage_path=None
    ):
        if not self.verify_if_index_exists(storage_path=storage_path):
            raise FileNotFoundError("O directorio não existe.")
        Settings.embed_model = embed_model
        index_storage_dir = self.storage_base_path if not storage_path else storage_path
        storage_context = StorageContext.from_defaults(persist_dir=index_storage_dir)
        self.index = load_index_from_storage(storage_context=storage_context)
        return self.index.as_retriever(similarity_top_k=3)


def data_ingest(knowladge_base_url: List[str]) -> List[Document]:

    reader = SimpleWebPageReader()
    documents = reader.load_data(knowladge_base_url)
    return documents


def augmant_metadata(node: Document) -> None:
    """Enriquece os metatados dos nodes adicionando a chave sections"""
    pattern = re.compile(r"(?<!#)##(?!#)\s(.+)")
    text = node.text
    # print(text)

    matches = re.finditer(pattern, text)
    list_of_sources = [str(match.group(1)) for match in matches]
    node.metadata["sections"] = list_of_sources


def get_data(knowladge_base: List[str]):
    reader = SimpleWebPageReader()
    documents = reader.load_data(knowladge_base)
    return documents


def generate_nodes(
    documents: List[Document], chunk_size: int = 350, chunck_overlap: int = 60
) -> List[Document]:
    spliter = SentenceSplitter(chunk_size=chunk_size, chunk_overlap=chunck_overlap)
    nodes = spliter.get_nodes_from_documents(documents=documents)

    # Aumentando os metadados dos chunks
    for node in nodes:
        augmant_metadata(node)

    return nodes
