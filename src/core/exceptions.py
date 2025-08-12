from fastapi import HTTPException, status

accident_not_found_exception = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Accident not found",
)

chart_not_found_exception = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Chart not found",
)

dashboard_not_found_exception = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Dashboard not found",
)

concentration_not_found_exception = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Concentration not found",
)

unidentified_user_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Unable to retrieve user from request",
)

external_service_not_available_exception = HTTPException(
    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
    detail="External service not available",
)

external_service_bad_request_exception = HTTPException(
    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    detail="Bad request to external service",
)

external_service_failed_request_exception = HTTPException(
    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    detail="Request to external service failed",
)

district_not_found_exception = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="District not found",
)

date_filter_exception = HTTPException(
    status_code=status.HTTP_400_BAD_REQUEST,
    detail="Both dates must be defined or both dates must be omitted",
)

file_format_exception = HTTPException(
    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
    detail="File format is not supported",
)

unexpected_column_name_exception = HTTPException(
    status_code=status.HTTP_400_BAD_REQUEST,
    detail="Unexpected column name",
)

year_not_found_exception = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Year not found",
)

file_upload_failed_exception = HTTPException(
    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    detail="Failed to upload file",
)

chart_data_gathering_failed_exception = HTTPException(
    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
    detail="Failed to gather data for chart",
)

insufficient_database_privilege_exception = HTTPException(
    status_code=status.HTTP_403_FORBIDDEN,
    detail="Insufficient database privilege for SQL operation",
)

field_not_found_exception = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Field not found",
)

field_not_enum_exception = HTTPException(
    status_code=status.HTTP_400_BAD_REQUEST,
    detail="Field is not enum",
)

user_exists_exception = HTTPException(
    status_code=status.HTTP_400_BAD_REQUEST,
    detail="User with this username already exists",
)

invalid_credentials_exception = HTTPException(
    status_code=status.HTTP_401_UNAUTHORIZED,
    detail="Invalid username or password",
)


class ModelEncodeValidationError(Exception):
    def __init__(self, message) -> None:
        super().__init__(message)
