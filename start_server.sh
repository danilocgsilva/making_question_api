#!/bin/bash

uvicorn fastapi_mq_decorator_storage_example.main:app --reload --host 0.0.0.0
