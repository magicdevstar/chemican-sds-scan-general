import logging
import os

from fastapi import FastAPI

from app.core.config import settings
from opentelemetry import trace
from opentelemetry.exporter.cloud_trace import CloudTraceSpanExporter
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.asgi import OpenTelemetryMiddleware
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor
from opentelemetry.instrumentation.httpx import HTTPXClientInstrumentor
from opentelemetry.instrumentation.psycopg2 import Psycopg2Instrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor
from opentelemetry.instrumentation.sqlalchemy import SQLAlchemyInstrumentor
from opentelemetry.instrumentation.urllib3 import URLLib3Instrumentor
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor


def setup_tracing(app: FastAPI) -> None:
    """OpenTelemetryの設定を行う。
    設定の大半は環境変数から行う。
    https://opentelemetry.io/docs/specs/otel/configuration/sdk-environment-variables/

    Tracingの判定に使用する環境変数は次の通り。どちらの環境変数もない場合は tracing を行わない。
    + OTEL_EXPORTER_OTLP_ENDPOINT: 例)http://jaeger:4318, この環境変数がある場合OTLPで接続する。ローカル用。
    + OTEL_EXPORTER_GCP_TRACE_PROJECT_ID: <GCP プロジェクトID>。この環境変数がある場合、Cloud Traceを使用する。

    設定を推奨する環境変数と設定例は次のとおり
    + OTEL_SERVICE_NAME: サービス名
    + OTEL_RESOURCE_ATTRIBUTES: deployment.environment.name=<環境名>, 
        + 他はhttps://opentelemetry.io/docs/specs/semconv/resource/#semantic-attributes-with-dedicated-environment-variable を参考
    + OTEL_TRACES_SAMPLER: parentbased_traceidratio (サンプリングレートを指定する設定)
    + OTEL_TRACES_SAMPLER_ARG: 0.01-1 (parentbased_traceidratioの場合のサンプリングレート)
    """

    if settings.OTEL_EXPORTER_OTLP_ENDPOINT is None and settings.OTEL_EXPORTER_GCP_TRACE_PROJECT_ID is None:
        logging.info("no tracing")
        return

    if settings.OTEL_EXPORTER_GCP_TRACE_PROJECT_ID is not None:
        logging.info("setup tracing with Cloud Trace")
        exporter = CloudTraceSpanExporter()
    else:
        logging.info("setup tracing with OTLP")
        exporter = OTLPSpanExporter()

    span_processor = BatchSpanProcessor(span_exporter=exporter)
    tracer_provider = TracerProvider()
    tracer_provider.add_span_processor(span_processor=span_processor)
    # set tracer as global
    trace.set_tracer_provider(tracer_provider)

    # setup instrumentation
    # https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/fastapi/fastapi.html
    FastAPIInstrumentor.instrument_app(app)
    # https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/asgi/asgi.html
    OpenTelemetryMiddleware(app)
    # https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/sqlalchemy/sqlalchemy.html
    SQLAlchemyInstrumentor().instrument(enable_commenter=True, commenter_options={})
    # https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/psycopg2/psycopg2.html
    Psycopg2Instrumentor().instrument(enable_commenter=True, commenter_options={})
    # https://pypi.org/project/opentelemetry-instrumentation-httpx/
    HTTPXClientInstrumentor().instrument()
    # see about excludes and url filter -> https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/urllib3/urllib3.html
    URLLib3Instrumentor().instrument() 
    # see about excludes -> https://opentelemetry-python-contrib.readthedocs.io/en/latest/instrumentation/requests/requests.html
    RequestsInstrumentor().instrument()
