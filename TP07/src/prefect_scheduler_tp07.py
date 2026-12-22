"""Run the TP07 Prefect scheduler with the SQLite bulk-insert correction."""

import argparse
import asyncio
import logging

from prefect.server.services.scheduler import schedule_deployments
from prefect.settings.context import get_current_settings
from sqlalchemy import event
from sqlalchemy.orm import Session


def insert_flow_runs_as_core(execution):
    table = getattr(execution.statement, "table", None)
    if (
        execution.is_insert
        and getattr(table, "name", None) == "flow_run"
        and isinstance(execution.parameters, list)
    ):
        return execution.invoke_statement(execution_options={"dml_strategy": "raw"})


async def run_scheduler(once):
    interval = get_current_settings().server.services.scheduler.loop_seconds
    while True:
        await schedule_deployments()
        if once:
            return
        await asyncio.sleep(interval)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--once", action="store_true", help="Run one scheduling cycle.")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO)
    event.listen(Session, "do_orm_execute", insert_flow_runs_as_core, retval=True)
    asyncio.run(run_scheduler(args.once))


if __name__ == "__main__":
    main()
