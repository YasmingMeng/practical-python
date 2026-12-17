'''
Description: 
Date: 2026-12-09 23:38:22
LastEditTime: 2026-12-10 00:33:58
'''
from script.csvValidator import validate_csv_path
from script.analyser import analyszer_chunks
from script.analysis_models import AnalysisRequest, AnalysisResponse

def analyze_csv(
    request: AnalysisRequest
) -> AnalysisResponse:
    csv_path = validate_csv_path(request.input)
    merged_data = analyszer_chunks(csv_path, request.chunk_size)
    return AnalysisResponse.model_validate(merged_data)