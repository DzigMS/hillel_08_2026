FROM python:3.13-slim

WORKDIR /tests
RUN mkdir "reports"

RUN apt-get update && apt-get install -y --no-install-recommends \
    nodejs \
    npm \
    && rm -rf /var/lib/apt/lists/*

RUN npm install -g allure \
    && npm cache clean --force

COPY ./requirements.txt /tests/
RUN pip install -r /tests/requirements.txt

RUN playwright install --with-deps chromium

COPY playwright_test.py page.py page_object_test.py selector.py /tests/

CMD ["pytest", "-v"]
#ENTRYPOINT []