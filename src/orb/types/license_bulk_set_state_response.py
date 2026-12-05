# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import List, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel

__all__ = ["LicenseBulkSetStateResponse", "Data", "DataLicense"]


class DataLicense(BaseModel):
    """
    Null when no license exists for this external id, or when the operation only cancelled unstarted licenses.
    """

    id: str

    end_date: Optional[datetime] = None

    external_license_id: str

    license_type_id: str

    start_date: datetime

    status: Literal["active", "inactive"]

    subscription_id: str


class Data(BaseModel):
    external_license_id: str

    license: Optional[DataLicense] = None
    """
    Null when no license exists for this external id, or when the operation only
    cancelled unstarted licenses.
    """

    license_type_id: str

    result: Literal["created", "reactivated", "deactivated", "unchanged"]


class LicenseBulkSetStateResponse(BaseModel):
    data: List[Data]
    """One result per operation, in request order."""
