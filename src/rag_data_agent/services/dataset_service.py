
def create_dataset_metadata(
    file_id: str,
    filename: str,
    file_type: str,
    storage_type: str,
    table_name: str = None
):
    return {
        "file_id": file_id,
        "filename": filename,
        "file_type": file_type,
        "storage_type": storage_type,
        "table_name": table_name,
        "status": "completed"
    }
