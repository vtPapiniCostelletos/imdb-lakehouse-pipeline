FROM apache/airflow:3.3.1-python3.12

ARG AIRFLOW_VERSION=3.3.1
ARG PYTHON_VERSION=3.12

# Java: the Airflow image ships without a JVM, and PySpark cannot run without
USER root
RUN apt-get update \
 && apt-get install -y --no-install-recommends default-jre-headless \
 && ln -s "$(dirname "$(dirname "$(readlink -f "$(which java)")")")" /opt/java \
 && apt-get clean \
 && rm -rf /var/lib/apt/lists/*
ENV JAVA_HOME=/opt/java

USER airflow

# Requeriments: install Python packages from Requirements.txt
COPY Requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt \
    --constraint "https://raw.githubusercontent.com/apache/airflow/constraints-${AIRFLOW_VERSION}/constraints-${PYTHON_VERSION}.txt"

# dbt in an isolated venv (avoids dependency conflicts with Airflow)
#    *dbt-databricks ( SQL connector dbt and Databricks SQL. *Databricks SQL warehouse* )
#    After the first successful build, run "pip freeze" in the venv and pin the versions here
RUN python -m venv /opt/airflow/dbt-venv \
 && /opt/airflow/dbt-venv/bin/pip install --no-cache-dir dbt-databricks