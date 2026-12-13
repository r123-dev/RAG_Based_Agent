
def generate_report(
    question: str,
    sql_result=None,
    rag_result=None,
    analysis_result=None
):
    report = {
        "question": question,
        "sql_data": sql_result,
        "document_context": rag_result,
        "analysis": analysis_result
    }

    return report
