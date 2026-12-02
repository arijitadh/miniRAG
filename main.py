


from config.paths import RAW_DIR
from src.ingestion.file_discovery import FileDiscovery
from src.ingestion.loader_factory import LoaderFactory
from src.preprocessing.text_cleaner import TextCleaner
from src.chunking.section_chunker import SectionChunker
from src.embeddings.dense_embedder import DenseEmbedder
from src.indexing.dense_index import DenseIndex
from src.indexing.sparse_index import (SparseIndex)
from src.retrieval.dense_retriever import DenseRetriever
from src.retrieval.sparse_retriever import SparseRetriever
from src.retrieval.hybrid_retriever import HybridRetriever
from src.reranking.bert_reranker import BERTReranker
import streamlit as st


def print_chunk_statistics(chunks):

    lengths = [ len(chunk.content.split()) for chunk in chunks ]

    small_chunks = [ chunk for chunk in chunks if len(chunk.content.split()) < 50 ]

    print("\nCHUNK STATISTICS")
    print("=" * 50)

    print( f"Min words: " f"{min(lengths)}" )

    print( f"Max words: "f"{max(lengths)}")

    print(f"Average words: " f"{sum(lengths)/len(lengths):.0f}")

    print( f"Chunks under 50 words: " f"{len(small_chunks)}")

@st.cache_resource
def load_rag_components():

    discovery = FileDiscovery(RAW_DIR)

    factory = LoaderFactory()

    cleaner = TextCleaner()

    chunker = SectionChunker()

    embedder = DenseEmbedder()

    dense_index = DenseIndex()
    dense_index.load()

    sparse_index = SparseIndex() 
    sparse_index.load()

    reranker = BERTReranker()

    retriever = DenseRetriever(dense_index)

    sparse_retriever = SparseRetriever(sparse_index)

    hybrid_retriever = HybridRetriever(retriever, sparse_retriever)

    return (discovery, factory, cleaner, chunker, embedder, dense_index, sparse_index, reranker, hybrid_retriever)


def main():

    (discovery, factory, cleaner, chunker, embedder, dense_index, sparse_index, reranker, hybrid_retriever) = load_rag_components()

    #files = (discovery.discover_files())

    # query = ("What are the responsibilities of the Board ?" )   

    st.title('Banking RAG Assistant') 

    query = st.text_input('Ask a question?')

    if st.button('Search'):
        
        if not query.strip():

            st.warning('Please enter a question')

            return



        with st.spinner('Searching'):

            hybrid_results = (hybrid_retriever.search(query, top_k= 20))

            results = reranker.rerank( query, hybrid_results, top_k=5)
            #dense_results = retriever.search(query, top_k=15) 

            print("SEARCH COMPLETED")


        st.success('Results found')

        for idx, result in enumerate(results, start = 1):

            st.subheader(f"Result {idx}")

            st.write(f"Score: " f"{result['score']:.4f}")  

            #st.write(f"source: {result['chunk']['metadata'].get('source_file')}" )

            st.write(f"Heading: {result['chunk']['heading']}")

            with st.expander("View Context"):
                st.write(result['chunk']['content'])

            


if __name__ == "__main__":

    main()
