import uuid

from fastapi import APIRouter, HTTPException, status
from psycopg.errors import CheckViolation, UniqueViolation
from sqlalchemy.exc import IntegrityError

from app.api.dependencies import CurrentUserId, MetricServiceDep
from app.schemas import MetricCreate, MetricResponse, MetricUpdate

router = APIRouter(prefix="/pages/{page_id}", tags=["Metrics"])

def handle_metric_error(exc: IntegrityError) -> None:
    if isinstance(exc.orig, UniqueViolation) and exc.orig.diag.constraint_name == "uq_metric_page":
        raise HTTPException(409, "A metric already exists for this page") from exc
    if isinstance(exc.orig, CheckViolation):
        if exc.orig.diag.constraint_name == "ck_metric_step_positive":
            raise HTTPException(422, "Step must be greater than zero") from exc
        if exc.orig.diag.constraint_name == "ck_metric_value_range":
            raise HTTPException(422, "Minimum cannot exceed maximum") from exc


@router.post("/metrics",response_model=MetricResponse,status_code=status.HTTP_201_CREATED)
async def create_metric(page_id:uuid.UUID,user_id:CurrentUserId,data:MetricCreate,metrics:MetricServiceDep):
    try:
        metric = await metrics.create_metric(user_id,page_id,data)
    except IntegrityError as exc:
        handle_metric_error(exc)
        raise

    if metric is None:
        raise HTTPException(404,"Page not found")

    return metric

@router.get("/metric", response_model=MetricResponse)
async def get_metric_by_page(
    page_id: uuid.UUID, user_id: CurrentUserId, metrics: MetricServiceDep
):
    metric = await metrics.get_metric_by_page(user_id, page_id)
    if metric is None:
        raise HTTPException(404, "Metric not found")
    return metric


@router.get("/metrics/{metric_id}",response_model=MetricResponse)
async def get_metric(page_id:uuid.UUID,metric_id:uuid.UUID,user_id:CurrentUserId,metrics:MetricServiceDep):
    metric = await metrics.get_metric(user_id,page_id,metric_id)
    if metric is None:
        raise HTTPException(404,"Metric not found")
    return metric

@router.patch("/metrics/{metric_id}",response_model=MetricResponse)
async def update_metric(page_id:uuid.UUID,user_id:CurrentUserId,metric_id:uuid.UUID,data:MetricUpdate,metrics:MetricServiceDep):
    try:
        metric = await metrics.update_metric(user_id,page_id,metric_id,data)
    except IntegrityError as exc:
        handle_metric_error(exc)
        raise

    if metric is None:
        raise HTTPException(404,"Metric not found")
    return metric
