from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_text_splitters import RecursiveCharacterTextSplitter

# -------- CONFIG --------
def get_llm(model_name="gpt-4o-mini"):
    return ChatOpenAI(model=model_name, temperature=0)

# -------- TEXT SPLITTER --------
def split_text(document, chunk_size=1000, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    return splitter.split_text(document)

# -------- MAP STEP --------
def map_summarize(llm, chunks):
    prompt = ChatPromptTemplate.from_template(
        "Summarize the following text:\n\n{text}"
    )

    chain = prompt | llm | StrOutputParser()

    summaries = [chain.invoke({"text": chunk}) for chunk in chunks]
    return summaries

# -------- REDUCE STEP --------
def reduce_summarize(llm, summaries):
    combined = "\n\n".join(summaries)

    prompt = ChatPromptTemplate.from_template(
        "Combine the following summaries into a final concise summary:\n\n{text}"
    )

    chain = prompt | llm | StrOutputParser()
    return chain.invoke({"text": combined})

# -------- REFINE STEP --------
def refine_summarize(llm, chunks):
    prompt = ChatPromptTemplate.from_template(
        "Existing summary:\n{summary}\n\nRefine with new context:\n{text}"
    )

    chain = prompt | llm | StrOutputParser()

    summary = ""
    for chunk in chunks:
        summary = chain.invoke({"summary": summary, "text": chunk})

    return summary

# -------- MAIN PIPELINE --------
def summarize(document, strategy="map_reduce", model="gpt-4o-mini"):
    llm = get_llm(model)
    chunks = split_text(document)

    if strategy == "map_reduce":
        summaries = map_summarize(llm, chunks)
        final_summary = reduce_summarize(llm, summaries)

    elif strategy == "refine":
        final_summary = refine_summarize(llm, chunks)

    else:
        raise ValueError("Invalid strategy")

    return {
        "summary": final_summary,
        "metadata": {
            "strategy": strategy,
            "chunks_processed": len(chunks),
        }
    }

# -------- RUN --------
if __name__ == "__main__":
    doc = open("sample.txt").read()

    result = summarize(doc, strategy="map_reduce")
    print(result["summary"])
    print(result["metadata"])